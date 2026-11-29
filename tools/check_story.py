#!/usr/bin/env python3
"""Validate the generated Ballywobble story page against its manifest."""
from __future__ import annotations

import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "story" / "manifest.json"
OUTPUT = ROOT / "index.html"


class SectionParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.section_ids: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "section":
            return
        values = dict(attrs)
        section_id = values.get("id")
        if section_id:
            self.section_ids.append(section_id)


def main() -> int:
    if not MANIFEST.is_file():
        raise SystemExit("Missing story/manifest.json")
    if not OUTPUT.is_file():
        raise SystemExit("Missing generated index.html; run python3 tools/build.py first")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    content = manifest.get("content")
    if not isinstance(content, list):
        raise SystemExit("Manifest 'content' must be a list")

    expected = [
        item.get("id")
        for item in content
        if isinstance(item, dict) and item.get("kind") == "chapter"
    ]
    if any(not isinstance(item, dict) for item in content):
        raise SystemExit("Every manifest content entry must be an object")
    if any(not isinstance(section_id, str) or not section_id for section_id in expected):
        raise SystemExit("Every chapter must have a non-empty section id")
    duplicates = [key for key, count in Counter(expected).items() if count > 1]
    if duplicates:
        raise SystemExit(f"Duplicate chapter ids in manifest: {', '.join(duplicates)}")

    parser = SectionParser()
    parser.feed(OUTPUT.read_text(encoding="utf-8"))
    actual_counts = Counter(parser.section_ids)
    missing = [section_id for section_id in expected if actual_counts[section_id] == 0]
    repeated = [section_id for section_id in expected if actual_counts[section_id] > 1]
    if missing:
        raise SystemExit(f"Generated page is missing chapter sections: {', '.join(missing)}")
    if repeated:
        raise SystemExit(f"Generated page repeats chapter sections: {', '.join(repeated)}")

    print(f"Story checks passed: {len(expected)} chapter sections found exactly once.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
