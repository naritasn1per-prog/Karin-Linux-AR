#!/usr/bin/env python3
"""Generate draft translations locally using an extracted Argos English–Arabic model."""

import argparse
import importlib.util
import json
import re
from pathlib import Path

LOCALIZER = Path(__file__).with_name("localize-ar.py")
spec = importlib.util.spec_from_file_location("karin_localizer", LOCALIZER)
localizer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(localizer)
PROTECTED = re.compile(
    localizer.TOKENS.pattern
    + r"|\*\*|^\s*(?:#{2,}\s+|>\s+|[-*]\s+)|[|$]|(?<!\w)[A-Z][A-Z0-9]{1,}(?!\w)"
)


def draft_line(source, translate):
    protected = []

    def mask(match):
        protected.append(match[0])
        return f" KARINKEEP{len(protected):04d} "

    masked = PROTECTED.sub(mask, source)
    translated = translate(masked)
    references = re.findall(r"KARINKEEP\d+", translated)
    labels = [f"KARINKEEP{number:04d}" for number in range(1, len(protected) + 1)]
    if references == labels and localizer.ARABIC.search(translated):
        for label, token in zip(labels, protected):
            translated = translated.replace(label, token, 1)
        return translated.strip()

    # Some models copy a sentence containing an unfamiliar placeholder. Translate the
    # surrounding fragments individually as a fallback, keeping the code verbatim.
    result = []
    position = 0

    def fragment(text):
        stripped = text.strip()
        if not re.search(r"[A-Za-z]{2,}", stripped):
            return text
        leading = len(text) - len(text.lstrip())
        trailing = len(text.rstrip())
        return text[:leading] + translate(stripped).strip() + text[trailing:]

    for match in PROTECTED.finditer(source):
        result.extend((fragment(source[position:match.start()]), match[0]))
        position = match.end()
    result.append(fragment(source[position:]))
    translated = "".join(result)
    if not localizer.ARABIC.search(translated):
        raise ValueError("the model returned no Arabic text")
    return translated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path)
    parser.add_argument("drafts", type=Path, help="separate JSON file for review")
    parser.add_argument("--model", type=Path, required=True, help="directory containing model/ and sentencepiece.model")
    args = parser.parse_args()
    if args.batch.resolve() == args.drafts.resolve():
        parser.error("drafts must be saved separately from the source batch")

    batch = json.loads(args.batch.read_text())
    if batch["base"] != localizer.BASE:
        parser.error("the source revision differs from this checkout")
    if args.drafts.exists():
        drafts = json.loads(args.drafts.read_text())
        def identity(item):
            return item["path"], item["line"], item["source"]

        if drafts["base"] != batch["base"] or list(map(identity, drafts["items"])) != list(map(identity, batch["items"])):
            parser.error("existing drafts refer to a different batch")
    else:
        drafts = batch

    try:
        from ctranslate2 import Translator
        from sentencepiece import SentencePieceProcessor
    except ImportError:
        parser.error("install ctranslate2 and sentencepiece in a local virtual environment")

    tokenizer = SentencePieceProcessor(model_file=str(args.model / "sentencepiece.model"))
    engine = Translator(str(args.model / "model"), device="cpu", intra_threads=2)

    def translate(source):
        tokens = tokenizer.encode(source, out_type=str)
        result = engine.translate_batch([tokens], beam_size=2)
        return tokenizer.decode(result[0].hypotheses[0])

    temporary = args.drafts.with_suffix(".tmp")
    for item in drafts["items"]:
        if item.get("draft") or item.get("arabic"):
            continue
        try:
            item["draft"] = draft_line(item["source"], translate)
            item.pop("error", None)
        except ValueError as error:
            item["error"] = str(error)
        temporary.write_text(json.dumps(drafts, ensure_ascii=False, indent=2) + "\n")
        temporary.replace(args.drafts)


if __name__ == "__main__":
    main()
