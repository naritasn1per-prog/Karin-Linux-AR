#!/usr/bin/env python3
"""Apply reviewed Arabic prose by original line number and verify the asset inventory."""

import argparse
import json
import re
import subprocess
from pathlib import Path

BASE = "fc6d15547f56abea6004e1f4b5488e968f2cd01f"
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ("assets/commands", "assets/basics", "assets/tips.md")
ARABIC = re.compile(r"[\u0621-\u064A]")
TOKENS = re.compile(r"`+[^`]*`+|\]\([^)]*\)|(?:https?://|/)[\w./%#?&=~+-]+|(?<!\w)--?[\w][\w-]*|\$\{?\w+\}?")
LOCKED = re.compile(r"^\s*(?:`{3,}|<!--|# |\|)|^\s*$")


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def render(path, original, changes):
    lines = original.splitlines(keepends=True)
    in_fence = False
    for index, line in enumerate(lines, 1):
        replacement = changes.pop(str(index), None)
        fence = line.lstrip().startswith("```")
        if replacement is not None:
            prefix = re.match(r"^\s*(?:#{2,}\s+|>\s+|[-*]\s+|\*\*)?", line)[0]
            if (
                in_fence or LOCKED.match(line)
                or "\n" in replacement or "\r" in replacement
                or not ARABIC.search(replacement)
                or not replacement.startswith(prefix)
                or line.count("**") != replacement.count("**")
                or TOKENS.findall(line) != TOKENS.findall(replacement)
            ):
                raise ValueError(f"{path}:{index}: protected content or Markdown changed")
            lines[index - 1] = replacement + ("\n" if line.endswith("\n") else "")
        if fence and line.count("```") == 1:
            in_fence = not in_fence
    if changes:
        raise ValueError(f"{path}: invalid line numbers {', '.join(changes)}")
    return "".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write the reviewed prose to its original files")
    args = parser.parse_args()
    reviewed = json.loads((ROOT / "localization/ar/reviewed.json").read_text())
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
    if touched - reviewed.keys():
        raise SystemExit(f"Changes lack review records: {sorted(touched-reviewed.keys())}")
    index = []
    for path, changes in sorted(reviewed.items()):
        original = git("show", f"{BASE}:{path}").decode("utf-8")
        expected = render(path, original, dict(changes))
        target = ROOT / path
        if args.apply:
            target.write_bytes(expected.encode("utf-8"))
        elif target.read_bytes() != expected.encode("utf-8"):
            raise SystemExit(f"{path}: content differs from the reviewed translation")
        if path.startswith("assets/commands/") and expected.startswith("# TAGLINE\n"):
            tagline = next((line for line in expected.splitlines()[1:] if line.strip()), "")
            if ARABIC.search(tagline):
                index.append(f"{target.stem}\t{tagline}\n")
    index_path = ROOT / "assets/arabic-command-search.tsv"
    index_contents = "".join(index).encode("utf-8")
    if args.apply:
        index_path.write_bytes(index_contents)
    elif index_path.read_bytes() != index_contents:
        raise SystemExit("Arabic search index differs from the reviewed taglines")
    markdown = {path for path in baseline if path.endswith(".md")}
    commands = {path for path in markdown if path.startswith("assets/commands/")}
    print(json.dumps({
        "command_pages": len(commands),
        "content_pages": len(markdown),
        "pages_with_reviewed_prose": len(reviewed),
        "reviewed_lines": sum(map(len, reviewed.values())),
        "unreviewed_pages": sorted(markdown - reviewed.keys()),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
