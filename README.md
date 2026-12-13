# lower-wobbling

**The Greenhouse at Ballywobble** — a story about an ordinary village doing something rather extraordinary.

## Project areas

- `STORY.md` — story bible and canon.
- `CHAPTER_GUIDE.md` — chapter navigation and summaries.
- `editorial/` — internal editorial guidance, continuity records and framework notes.
- `research/` — author-facing research library with evidence, practical constraints and source links.
- `companion/` — reader-facing supplemental material exploring subjects raised by the novel.
- `story/chapters/` — one HTML file per chapter.
- `story/interludes/` — noticeboard and forum/thread interludes.
- `story/manifest.json` — reading order.
- `template.html` — website shell, styling and behaviour.
- `index.html` — generated website; do not edit by hand.

Research and companion material support the novel but do not establish story canon. If research suggests a change to the story, discuss it with the author and update `STORY.md` only after approval.

## Build

Requires Python 3; no third-party packages:
```bash
python3 tools/build.py
```
The build joins the original HTML fragments into `index.html`. Original markup is retained, including emphasis, figures, tables and interlude formatting.

## Chapter word counts

To get a word-count snapshot without rebuilding or changing the website:
```bash
python3 tools/chapter_stats.py
```
The report follows the chapter order and titles in `story/manifest.json`, counts visible text in each chapter source file, and shows the story total (including the prologue and epilogue), the appendix separately, and the shortest and longest story sections. Interludes and section dividers are excluded. Add `--include-appendix` to print a combined total as well. The script uses only Python's standard library.

## AI editing and research workflow

Read `WORKFLOW.md` and `AGENTS.md` before starting. For a chapter edit, give your agent only the relevant part of `STORY.md`, the target file under `story/chapters/`, and adjacent chapters only when needed. If the task touches the five INTEGRAL systems, community technology, resource coordination or federation, also provide `editorial/INTEGRAL_IN_STORY.md`. For real-world plausibility, consult only the relevant notes in `research/`. For reader-facing material, follow `companion/README.md`. Avoid sending `index.html` to prose-editing agents.
