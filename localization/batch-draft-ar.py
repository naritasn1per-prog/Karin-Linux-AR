#!/usr/bin/env python3
"""Translate deduplicated prose locally in token-bounded batches, with SQLite checkpoints."""

import argparse
from contextlib import ExitStack
import hashlib
import json
import os
import re
import runpy
import sqlite3
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCALIZER = runpy.run_path(str(HERE / "localize-ar.py"))
ARABIC = LOCALIZER["ARABIC"]
TOKENS = LOCALIZER["TOKENS"]
GLOSSARY = json.loads((HERE / "ar/glossary.json").read_text())
MEMORY = json.loads((HERE / "ar/memory.json").read_text())
WORD = re.compile(r"[A-Za-z]{2,}")
COMMAND_NAMES = frozenset((HERE.parent / "assets/commands/index.txt").read_text().splitlines())
IDENTIFIER = re.compile(r"(?<![\w.-])[A-Za-z0-9][\w.-]*(?![\w.-])")
OPTION = re.compile(r"(?:`+[^`]*`+|\]\([^)]*\)|https?://[^\s)>]+|(?<!\w)/[\w./%#?&=~+-]+|"
                    r"(?<!\w)--?[\w][\w-]*|\$\{[^}]*\}|\$\([^)]*\)|\$[\w@#?*!-]+|"
                    r"\b[\w-]+(?:\.[\w-]+)+\b|\b[A-Z][A-Z0-9]{1,}\b|"
                    r"\b(?:Linux|Unix|Bash|Python|Debian|Ubuntu|GitHub|Git|Perl|sudo|root)\b|"
                    r"^\s*(?:#{2,}\s+|>\s+|[-*]\s+)|\*\*|(?<!\w)_[a-z][\w-]*_(?!\w)|_+|\||"
                    r"\b(?:Ctrl|Alt|Shift)(?:\+[\w]+)+\b)")
GLOSSARY_NAMES = "|".join(re.escape(term) for term in sorted(GLOSSARY, key=len, reverse=True))
TERMS = re.compile(r"\b(?:" + GLOSSARY_NAMES + r")\b", re.IGNORECASE)
TABLE_CELL = re.compile(r"(?<!\\)\|")


def plan(item):
    source = item["source"]
    if source in MEMORY and source.startswith("> "):
        return [(False, MEMORY[source])]
    stem = Path(item["path"]).stem
    command = re.compile(r"(?<![\w.-])" + re.escape(stem) + r"(?![\w.-])") if stem else None
    protected = [m.span() for m in OPTION.finditer(source)]
    if command:
        protected.extend(m.span() for m in command.finditer(source))
    for match in IDENTIFIER.finditer(source):
        literal = match[0]
        if "-" in literal and f"{literal}.md" in COMMAND_NAMES:
            protected.append(match.span())
    command_phrase = stem.replace("-", " ")
    for markup in re.finditer(r"\*\*([^*]+)\*\*", source):
        literal = markup[1]
        if (
            f"{literal}.md" in COMMAND_NAMES
            or literal == command_phrase
            or literal.endswith(" " + command_phrase.split()[-1]) and literal.startswith(stem.split("-")[0] + "-")
            or re.search(r"&&|\|\||;|=>|[\w]/[\w]|^-[\w-]|[=][^ ]", literal)
        ):
            protected.append(markup.span())
    if source.startswith("|"):
        cells = list(TABLE_CELL.finditer(source))
        if len(cells) > 2 and "**" in source[cells[0].end():cells[1].start()]:
            protected.append((cells[0].start(), cells[1].end()))
    fragments = []
    position = 0

    def prose(text):
        start = 0
        for match in TERMS.finditer(text):
            append_prose(text[start:match.start()])
            fragments.append((False, GLOSSARY[match[0].lower()]))
            start = match.end()
        append_prose(text[start:])

    def append_prose(text):
        core = text.strip()
        if core and WORD.search(core):
            fragments.extend(((False, text[:len(text) - len(text.lstrip())]), (True, core),
                              (False, text[len(text.rstrip()):])))
        else:
            fragments.append((False, text))

    for start, end in sorted(protected):
        if start > position:
            prose(source[position:start])
        if end > position:
            fragments.append((False, source[max(start, position):end]))
            position = end
    prose(source[position:])
    return fragments


def verify(source, draft):
    if not ARABIC.search(draft) or "\n" in draft or "\r" in draft:
        return "missing Arabic or invalid line break"
    if TOKENS.findall(source) != TOKENS.findall(draft):
        return "protected tokens differ"
    if source.count("**") != draft.count("**") or source.count("|") != draft.count("|"):
        return "Markdown structure differs"
    if re.match(r"^\s*(?:#{2,}\s+|>\s+|[-*]\s+|\*\*)?", source)[0] != re.match(
        r"^\s*(?:#{2,}\s+|>\s+|[-*]\s+|\*\*)?", draft
    )[0]:
        return "Markdown prefix differs"
    return None


def engine(model, workers, token_budget, beam):
    from ctranslate2 import Translator
    from sentencepiece import SentencePieceProcessor

    tokenizer = SentencePieceProcessor(model_file=str(model / "sentencepiece.model"))
    target_model = model / "target.spm"
    decoder = SentencePieceProcessor(model_file=str(target_model)) if target_model.is_file() else tokenizer
    model_config = model / "model/config.json"
    config = json.loads(model_config.read_text()) if model_config.is_file() else {}
    marian_eos = target_model.is_file() and not config.get("add_source_eos", False)
    translator = Translator(str(model / "model"), device="cpu", compute_type="int8",
                            inter_threads=workers, intra_threads=1)

    def translate(lines):
        encoded = [tokenizer.encode(line, out_type=str) for line in lines]
        if marian_eos:
            for tokens in encoded:
                tokens.append(config.get("eos_token", "</s>"))
        # Avoid letting a short fragment generate a very long repetition. A result
        # at the decoding ceiling is treated as incomplete and sent to fallback.
        maximum = min(512, max(24, max(map(len, encoded)) * 3 + 8))
        output = translator.translate_batch(
            encoded, max_batch_size=token_budget, batch_type="tokens", beam_size=beam,
            max_input_length=0, max_decoding_length=maximum, asynchronous=True,
        )
        results = [entry.result().hypotheses[0] for entry in output]
        return [decoder.decode(tokens).strip() if len(tokens) < maximum else "" for tokens in results]


    return translate


def onnx_engine(model, modules, workers, stack):
    process = stack.enter_context(subprocess.Popen(
        ["node", str(HERE / "onnx-draft-worker.mjs"), str(modules), str(model), str(workers)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
    ))
    stack.callback(process.terminate)

    def translate(lines):
        output = []
        # ONNX uses padded tensors. Keep its independently bounded micro-batches small.
        for start in range(0, len(lines), 8):
            process.stdin.write(json.dumps(lines[start:start + 8], ensure_ascii=False) + "\n")
            process.stdin.flush()
            reply = process.stdout.readline()
            if not reply:
                raise RuntimeError("offline ONNX worker exited before returning translations")
            response = json.loads(reply)
            if "error" in response:
                raise RuntimeError(response["error"])
            output.extend(response["output"])
        return output

    return translate


def fingerprint(model):
    digest = hashlib.sha256()
    if (model / "sentencepiece.model").is_file():
        files = [model / "sentencepiece.model", *(model / "model").iterdir()]
        if (model / "target.spm").is_file():
            files.append(model / "target.spm")
    else:
        files = model.rglob("*")
    for path in sorted(files):
        if path.is_file():
            digest.update(path.name.encode())
            with path.open("rb") as source:
                for block in iter(lambda: source.read(1024 * 1024), b""):
                    digest.update(block)
    return digest.hexdigest()


def write_json(path, data):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    temporary.replace(path)


def default_workers():
    workers = len(os.sched_getaffinity(0))
    quota = Path("/sys/fs/cgroup/cpu.max")
    if quota.is_file():
        available, period = quota.read_text().split()
        if available != "max":
            workers = min(workers, max(1, int(available) // int(period)))
    return min(workers, 8)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path)
    parser.add_argument("drafts", type=Path)
    parser.add_argument("--model", type=Path, required=True)
    alternate = parser.add_mutually_exclusive_group()
    alternate.add_argument("--fallback-model", type=Path, help="another local CTranslate2 model")
    alternate.add_argument("--onnx-model", type=Path, help="offline Transformers.js ONNX fallback model")
    parser.add_argument("--node-modules-root", type=Path, help="directory with the Transformers.js installation")
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=default_workers())
    parser.add_argument("--token-budget", type=int, default=768)
    parser.add_argument("--retry-errors", action="store_true", help="retry failed rows while keeping successful drafts")
    parser.add_argument("--max-lines", type=int, help="cap rows attempted this invocation")
    parser.add_argument("--chunk-lines", type=int, default=256)
    args = parser.parse_args()
    outputs = [args.batch, args.drafts, args.report, args.cache]
    if len({p.resolve() for p in outputs}) != len(outputs):
        parser.error("input, output, cache, and report must be different files")
    if min(args.workers, args.token_budget, args.chunk_lines, args.max_lines or 1) < 1 or args.max_lines == 0:
        parser.error("batch limits and workers must be positive")
    if bool(args.onnx_model) != bool(args.node_modules_root):
        parser.error("--onnx-model and --node-modules-root must be used together")
    batch = json.loads(args.batch.read_text())
    if batch["base"] != LOCALIZER["BASE"]:
        parser.error("the source revision differs from this checkout")
    rows = batch["items"]
    identities = [(row["path"], row["line"], row["source"]) for row in rows]
    if len({key[:2] for key in identities}) != len(rows):
        parser.error("duplicate page and line in batch")
    if args.drafts.exists():
        previous = json.loads(args.drafts.read_text())
        if previous["base"] != batch["base"] or [
            (r["path"], r["line"], r["source"]) for r in previous["items"]
        ] != identities:
            parser.error("existing drafts refer to a different batch")
        rows = previous["items"]

    started = time.monotonic()
    profile = fingerprint(args.model)
    alternate_model = args.fallback_model or args.onnx_model
    alternate_profile = fingerprint(alternate_model) if alternate_model else ""
    if profile == alternate_profile:
        parser.error("fallback must use different model weights")
    args.cache.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(args.cache, timeout=30) as db, ExitStack() as stack:
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("CREATE TABLE IF NOT EXISTS fragments (profile TEXT, source TEXT, arabic TEXT,"
                   " PRIMARY KEY(profile, source)) WITHOUT ROWID")
        primary = engine(args.model, args.workers, args.token_budget, beam=1)
        fallback = None
        processed = hits = generated = repeated = fallback_attempts = fallback_recovered = 0
        retry_key = (alternate_profile or profile) + (":onnx" if args.onnx_model else ":beam4")
        pending = [row for row in rows if not row.get("arabic") and not row.get("draft")
                   and (not row.get("error") or (args.retry_errors and row.get("retry_profile") != retry_key))]
        queued = len(pending)
        pending = pending[:args.max_lines]
        for offset in range(0, len(pending), args.chunk_lines):
            chunk = pending[offset:offset + args.chunk_lines]
            plans = [plan(row) for row in chunk]
            occurrences = [text for parts in plans for translate, text in parts if translate]
            candidates = list(dict.fromkeys(occurrences))
            repeated += len(occurrences) - len(candidates)

            def translations(sources, version, run):
                nonlocal hits, generated
                values = {}
                missing = []
                for source in sources:
                    record = db.execute("SELECT arabic FROM fragments WHERE profile=? AND source=?",
                                        (version, source)).fetchone()
                    if record:
                        values[source] = record[0]
                        hits += 1
                    else:
                        missing.append(source)
                if missing:
                    results = run(missing)
                    generated += len(missing)
                    for text, arabic in zip(missing, results, strict=True):
                        values[text] = arabic
                    db.executemany("INSERT OR REPLACE INTO fragments VALUES (?, ?, ?)",
                                   ((version, text, values[text]) for text in missing))
                    db.commit()
                return values

            def assemble(row, parts, values):
                draft = "".join(values[text] if translate else text for translate, text in parts)
                if any(translate and not ARABIC.search(values[text]) for translate, text in parts):
                    return draft, "one or more prose fragments remain untranslated"
                return draft, verify(row["source"], draft)

            values = translations(candidates, profile + ":greedy", primary)
            initial = [assemble(row, parts, values) for row, parts in zip(chunk, plans, strict=True)]
            failed = list(dict.fromkeys(
                text for parts, (_, error) in zip(plans, initial, strict=True) if error
                for translate, text in parts if translate and (
                    not ARABIC.search(values[text])
                    or (alternate_model and error != "one or more prose fragments remain untranslated")
                )
            ))
            recovered = {}
            if failed:
                fallback_attempts += len(failed)
                if fallback is None:
                    if args.onnx_model:
                        fallback = onnx_engine(args.onnx_model, args.node_modules_root, args.workers, stack)
                    else:
                        fallback = engine(
                            args.fallback_model or args.model, args.workers, args.token_budget,
                            beam=2 if args.fallback_model else 4,
                        )
                method = ":onnx" if args.onnx_model else ":beam2" if args.fallback_model else ":beam4"
                alternative = translations(failed, (alternate_profile or profile) + method, fallback)
                recovered = {text: draft for text, draft in alternative.items() if ARABIC.search(draft)}
                fallback_recovered += sum(not ARABIC.search(values[text]) for text in recovered)
            combined = values | recovered
            for row, parts, (draft, error) in zip(chunk, plans, initial, strict=True):
                if error and recovered:
                    alt_draft, alt_error = assemble(row, parts, combined)
                    if not alt_error:
                        draft, error = alt_draft, None
                row.pop("error", None)
                row.pop("retry_profile", None)
                if error:
                    row["error"] = error
                    row["retry_profile"] = retry_key
                else:
                    row["draft"] = draft
            processed += len(chunk)
            write_json(args.drafts, {**batch, "items": rows})
            elapsed = max(time.monotonic() - started, 0.001)
            stats = {
                "source_lines": len(rows),
                "processed_this_run": processed,
                "draft_lines": sum(bool(r.get("draft")) for r in rows),
                "failed_lines": sum(bool(r.get("error")) for r in rows),
                "approved_in_batch": sum(bool(r.get("arabic")) for r in rows),
                "remaining_in_batch": queued - processed,
                "elapsed_seconds": round(elapsed, 2),
                "lines_per_minute_this_run": round(processed * 60 / elapsed, 2),
                "unique_fragment_inferences": generated,
                "duplicate_fragments_avoided": repeated,
                "cache_hits": hits,
                "fallback_fragments": fallback_attempts,
                "fallback_recovered_fragments": fallback_recovered,
                "independent_fallback_model": bool(alternate_profile),
                "workers": args.workers,
                "token_budget": args.token_budget,
            }
            write_json(args.report, stats)
            print(f"{processed}/{len(pending)} rows · {stats['lines_per_minute_this_run']} rows/min", flush=True)


if __name__ == "__main__":
    main()
