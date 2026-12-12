#!/usr/bin/env python3
"""Print word counts for the chapters listed in story/manifest.json.

Uses only the Python standard library. Reads the source HTML fragments and
never modifies the story or generated website.
"""
from __future__ import annotations

import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "story" / "manifest.json"
WORD_RE = re.compile(r"\b[\w]+(?:[’'][\w]+)*(?:-[\w]+(?:[’'][\w]+)*)*\b")


class VisibleTextParser(HTMLParser):
    """Collect visible text while ignoring script, style and noscript content."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.ignored_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() in {"script", "style", "noscript"}:
            self.ignored_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in {"script", "style", "noscript"} and self.ignored_depth:
            self.ignored_depth -= 1

    def handle_data(self, data: str) -> None:
        if not self.ignored_depth:
            self.parts.append(data)


def count_words(path: Path) -> int:
    if not path.is_file():
        raise SystemExit(f"Missing chapter source: {path}")
    parser = VisibleTextParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    return len(WORD_RE.findall(" ".join(parser.parts)))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Show word counts for the story's chapter source files."
    )
    parser.add_argument(
        "--include-appendix",
        action="store_true",
        help="include the appendix in the main story total as well as listing it separately",
    )
    args = parser.parse_args()

    if not MANIFEST.is_file():
        raise SystemExit("Missing story/manifest.json")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = [
        item for item in manifest.get("content", [])
        if isinstance(item, dict) and item.get("kind") == "chapter"
    ]
    if not entries:
        raise SystemExit("No chapter entries found in story/manifest.json")

    results: list[tuple[str, int, bool]] = []
    for item in entries:
        relative_path = Path(item["path"])
        if relative_path.is_absolute() or ".." in relative_path.parts:
            raise SystemExit(f"Unsafe chapter path in manifest: {relative_path}")
        title = item.get("title") or relative_path.stem
        is_appendix = "appendix" in relative_path.stem.lower() or "appendix" in title.lower()
        results.append((title, count_words(ROOT / relative_path), is_appendix))

    story = [(title, words) for title, words, appendix in results if not appendix]
    appendices = [(title, words) for title, words, appendix in results if appendix]

    print("Chapter word counts")
    print("| Reading order | Section | Words |")
    print("|---:|---|---:|")
    for index, (title, words, is_appendix) in enumerate(results, start=1):
        label = f"{index} (appendix)" if is_appendix else str(index)
        print(f"| {label} | {title} | {words:,} |")

    story_total = sum(words for _, words in story)
    appendix_total = sum(words for _, words in appendices)
    print()
    print(f"Story total (including prologue and epilogue): {story_total:,} words")
    if appendices:
        print(f"Appendix total: {appendix_total:,} words")
    if args.include_appendix:
        print(f"Total including appendix: {story_total + appendix_total:,} words")

    if story:
        shortest = min(story, key=lambda item: item[1])
        longest = max(story, key=lambda item: item[1])
        print(f"Shortest story section: {shortest[0]} ({shortest[1]:,} words)")
        print(f"Longest story section: {longest[0]} ({longest[1]:,} words)")
        print(f"Story sections counted: {len(story)}")

    print("Note: interludes and section dividers are not included.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
