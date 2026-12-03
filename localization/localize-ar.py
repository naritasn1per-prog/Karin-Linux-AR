#!/usr/bin/env python3
"""Apply reviewed Arabic prose by original line number and verify the asset inventory."""

import argparse
import io
import json
import re
import subprocess
from pathlib import Path

BASE = "fc6d15547f56abea6004e1f4b5488e968f2cd01f"
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ("assets/commands", "assets/basics", "assets/tips.md")
ARABIC = re.compile(r"[\u0621-\u064A]")
TOKENS = re.compile(r"`+[^`]*`+|\]\([^)]*\)|(?:https?://|(?<![\w/])/)[\w./%#?&=~+-]+|(?<!\w)--?[\w][\w-]*|\$\{?\w+\}?")
REVIEW = ROOT / 'localization/ar/reviewed.json'
MEMORY = ROOT / 'localization/ar/memory.json'
PAGE_REVIEWS = ROOT / 'localization/ar/complete-pages.json'
PRESERVED = ROOT / 'localization/ar/preserved-lines.json'
LOCKED = re.compile(r"^\s*(?:`{3,}|<!--|# |\|)|^\s*$")


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def originals(paths):
    requests = "".join(f"{BASE}:{path}\n" for path in paths)
    output = io.BytesIO(subprocess.check_output(
        ["git", "-C", str(ROOT), "cat-file", "--batch"], input=requests.encode(),
    ))
    for path in paths:
        _, kind, size = output.readline().split()
        if kind != b"blob":
            raise ValueError(f"{path}: expected a source asset")
        yield path, output.read(int(size)).decode("utf-8")
        if output.read(1) != b"\n":
            raise ValueError(f"{path}: incomplete Git response")


def segments(path, original):
    fence = None
    in_comment = False
    section = ""
    for index, line in enumerate(original.splitlines(), 1):
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            delimiter = marker[1]
            if fence and delimiter[0] == fence[0] and len(delimiter) >= len(fence):
                fence = None
            elif not fence and delimiter not in line[marker.end():]:
                fence = delimiter
            continue
        if "<!--" in line:
            in_comment = True
        if in_comment:
            if "-->" in line:
                in_comment = False
            continue
        if fence:
            continue
        if line.startswith("# "):
            section = line[2:].strip().upper()
        if path.startswith("assets/commands/") and section in {
            "SYNOPSIS", "INSTALL", "SEE ALSO", "RESOURCES",
        }:
            continue
        tip_table = path == "assets/tips.md" and line.startswith("|")
        if (tip_table or not LOCKED.match(line)) and re.search(r"[A-Za-z]{2,}", TOKENS.sub("", line)):
            yield str(index), line


def render(path, original, changes):
    lines = original.splitlines(keepends=True)
    eligible = dict(segments(path, original))
    for index, replacement in changes.items():
        line = eligible.get(index)
        if line is None:
            raise ValueError(f"{path}:{index}: protected or missing source line")
        prefix = re.match(r"^\s*(?:#{2,}\s+|>\s+|[-*]\s+|\*\*)?", line)[0]
        if (
            "\n" in replacement or "\r" in replacement
            or not ARABIC.search(replacement)
            or not replacement.startswith(prefix)
            or line.count("**") != replacement.count("**")
            or (line.startswith("|") and (
                not replacement.endswith("|")
                or line.count("|") != replacement.count("|")
                or (re.findall(r"\*\*.*?\*\*", line) != re.findall(r"\*\*.*?\*\*", replacement))
            ))
            or TOKENS.findall(line) != TOKENS.findall(replacement)
        ):
            raise ValueError(f"{path}:{index}: protected content or Markdown changed")
        position = int(index) - 1
        ending = lines[position][len(line):]
        lines[position] = replacement + ending
    return "".join(lines)


def save_review(data):
    temporary = REVIEW.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    temporary.replace(REVIEW)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write the reviewed prose to its original files")
    batch = parser.add_mutually_exclusive_group()
    batch.add_argument("--export", type=Path, help="write the next untranslated batch as JSON")
    batch.add_argument("--import-reviewed", type=Path, help="validate and checkpoint a translated batch")
    parser.add_argument("--limit", type=int, default=250, help="maximum exported source lines")
    parser.add_argument("--scope", choices=("all", "commands", "basics", "tips"), default="all")
    parser.add_argument("--whole-pages", action="store_true", help="export all pending segments in each selected page")
    parser.add_argument("--after", help="resume export after this asset path")
    parser.add_argument("--path", action="append", default=[], help="select a specific asset path (repeatable)")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    reviewed = json.loads(REVIEW.read_text())
    memory = json.loads(MEMORY.read_text())
    page_reviews = set(json.loads(PAGE_REVIEWS.read_text()))
    preserved = json.loads(PRESERVED.read_text())
    incoming = {}
    if args.import_reviewed:
        payload = json.loads(args.import_reviewed.read_text())
        if payload["base"] != BASE:
            parser.error("batch source revision changed")
        for item in payload["items"]:
            if not item.get("arabic"):
                continue
            key = item["path"], item["line"]
            if key in incoming:
                parser.error(f"duplicate batch entry: {key}")
            incoming[key] = item
    baseline = set(git("ls-tree", "-r", "--name-only", BASE, "--", *ASSETS).decode().splitlines())
    current = {
        str(path.relative_to(ROOT))
        for folder in ASSETS
        for path in ([ROOT / folder] if (ROOT / folder).is_file() else (ROOT / folder).rglob("*"))
        if path.is_file()
    }
    if current != baseline or not reviewed.keys() <= baseline:
        raise SystemExit(f"Asset inventory mismatch. Missing: {sorted(baseline-current)}. Added: {sorted(current-baseline)}.")
    touched = set(git("diff", "--name-only", BASE, "--", *ASSETS).decode().splitlines())
    markdown = {path for path in baseline if path.endswith(".md")}
    commands = {path for path in markdown if path.startswith("assets/commands/")}
    unknown = (set(args.path) | page_reviews | preserved.keys()) - markdown
    if unknown:
        parser.error(f"unknown content paths: {', '.join(sorted(unknown))}")
    pending = []
    last_page = None
    batch_full = False
    incomplete = {}
    index = []
    rendered = {}
    reviewed_pages = set()
    changed = set()
    manual_lines = memory_lines = preserved_lines = 0
    for path, original in originals(sorted(markdown)):
        manual = reviewed.get(path, {})
        changes = {}
        page_pending = []
        missing = 0
        preserved_here = set(preserved.get(path, []))
        for line, source in segments(path, original):
            if line in preserved_here:
                preserved_here.remove(line)
                preserved_lines += 1
                continue
            if (path, line) in incoming:
                item = incoming.pop((path, line))
                if item["source"] != source or (line in manual and item["arabic"] != manual[line]):
                    raise ValueError(f"{path}:{line}: stale batch or conflicting review")
                manual[line] = item["arabic"]
                reviewed[path] = manual
            if line in manual:
                changes[line] = manual[line]
                manual_lines += 1
            elif source in memory and path in commands and source.startswith("> "):
                changes[line] = memory[source]
                memory_lines += 1
            else:
                missing += 1
                scope = "commands" if path in commands else "tips" if path == "assets/tips.md" else "basics"
                if (
                    args.export and not batch_full and args.scope in {"all", scope}
                    and (not args.path or path in args.path)
                    and (not args.after or path > args.after)
                ):
                    page_pending.append({"path": path, "line": line, "source": source, "arabic": ""})
        if page_pending:
            capacity = args.limit - len(pending)
            if args.whole_pages and pending and len(page_pending) > capacity:
                batch_full = True
            else:
                pending.extend(page_pending if args.whole_pages else page_pending[:capacity])
                last_page = path
                batch_full = len(pending) >= args.limit
        if missing:
            incomplete[path] = missing
        if preserved_here:
            raise ValueError(f"{path}: invalid preserved line numbers: {sorted(preserved_here)}")
        if manual.keys() - changes.keys():
            raise ValueError(f"{path}: review flags a protected or missing line")
        if changes:
            reviewed_pages.add(path)
            changed.add(path)
            expected = render(path, original, changes)
            rendered[path] = expected
            if path in commands and expected.startswith("# TAGLINE\n"):
                tagline = next((line for line in expected.splitlines()[1:] if line.strip()), "")
                if ARABIC.search(tagline):
                    index.append(f"{Path(path).stem}\t{tagline}\n")
    if incoming:
        raise ValueError(f"Unknown or protected batch lines: {list(incoming)[:5]}")
    if touched - changed:
        raise SystemExit(f"Changes lack review records: {sorted(touched-changed)}")
    if args.export:
        args.export.write_text(json.dumps({
            "base": BASE, "last_page": last_page if args.whole_pages else None, "items": pending,
        }, ensure_ascii=False, indent=2) + "\n")
        return
    remaining_reviewed = page_reviews & incomplete.keys()
    if remaining_reviewed or page_reviews - reviewed_pages:
        raise ValueError(f"Page review is incomplete: {sorted(remaining_reviewed | (page_reviews - reviewed_pages))}")
    if args.import_reviewed:
        save_review(reviewed)
    for path, expected in rendered.items():
        target = ROOT / path
        content = expected.encode("utf-8")
        if args.apply or args.import_reviewed:
            if target.read_bytes() != content:
                target.write_bytes(content)
        elif target.read_bytes() != content:
            raise SystemExit(f"{path}: content differs from the reviewed translation")
    index_path = ROOT / "assets/arabic-command-search.tsv"
    index_contents = "".join(index).encode("utf-8")
    if args.apply or args.import_reviewed:
        index_path.write_bytes(index_contents)
    elif index_path.read_bytes() != index_contents:
        raise SystemExit("Arabic search index differs from the reviewed taglines")
    reviewed_lines = manual_lines + memory_lines
    remaining_lines = sum(incomplete.values())
    candidate_lines = reviewed_lines + remaining_lines
    print(json.dumps({
        "command_pages": len(commands),
        "content_pages": len(markdown),
        "pages_with_reviewed_prose": len(reviewed_pages),
        "reviewed_lines": reviewed_lines,
        "remaining_candidate_lines": remaining_lines,
        "total_candidate_lines": candidate_lines,
        "candidate_lines_reviewed_pct": round(100 * reviewed_lines / candidate_lines, 4) if candidate_lines else 0,
        "fully_reviewed_pages": len(page_reviews),
        "partially_reviewed_pages": len(reviewed_pages - page_reviews),
        "untranslated_pages": len(markdown - reviewed_pages),
        "fully_reviewed_page_paths": sorted(page_reviews),
        "manual_lines": manual_lines,
        "audited_non_prose_lines": preserved_lines,
        "exact_memory_lines": memory_lines,
        "unreviewed_pages": sorted(markdown - reviewed_pages),
        "remaining_candidate_lines_by_page": incomplete,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
