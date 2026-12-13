# AGENTS.md — working on The Greenhouse at Ballywobble

## Source of truth
- STORY.md is canon for plot, characters, timeline, themes and open decisions.
- CHAPTER_GUIDE.md is a navigation aid and concise chapter summary; it does not override canon.
- editorial/INTEGRAL_IN_STORY.md is the framework reference for INTEGRAL principles and their possible story applications. It does not override STORY.md or establish new canon.
- editorial/BOARD_AND_GAUGE.md records the approved practical implementation of the Board and annoyance gauge; STORY.md remains the concise canon authority.
- editorial/VOICE_AND_DIALOGUE_GUIDANCE.md records the agreed editorial direction for character knowledge, voice, dialogue rhythm and humour. Use it alongside STORY.md; it does not authorise changes to plot canon.
- story/manifest.json defines reading order.
- story/chapters/*.html and story/interludes/*.html are editable story source.
- template.html contains website shell, CSS, JavaScript, title block and table of contents.
- index.html is generated output. Never edit it directly.

## Token-efficient reading workflow
1. Read WORKFLOW.md first for the shared author/AI collaboration process.
2. Read this file.
3. Read CHAPTER_GUIDE.md to locate relevant sections.
4. Read only relevant headings in STORY.md; do not load the whole bible by default.
5. Read the relevant parts of editorial/VOICE_AND_DIALOGUE_GUIDANCE.md when writing or revising character dialogue, character knowledge or humour.
6. If the task touches the INTEGRAL framework, the five systems, technology, resource coordination or federation, read the relevant parts of editorial/INTEGRAL_IN_STORY.md as well.
7. Read story/manifest.json to identify the target fragment and neighbours.
8. Read the target chapter and only adjacent material needed for continuity.
9. Do not read index.html for prose-editing tasks.
10. Use AI_TASK_TEMPLATE.md as the starting prompt for a focused writing task.

## Editing rules
- Work on one chapter or interlude per task unless asked otherwise.
- Edit only the requested fragment; do not rewrite or summarise other chapters.
- Fragments are HTML, not Markdown. Preserve valid HTML, classes, IDs, figures, links and semantic structure.
- Preserve inline strong/emphasis, paragraph boundaries and horizontal-rule dividers.
- Do not change section IDs or manifest order unless asked.
- Never invent canon to resolve an open thread. Ask the author first.
- Keep en-GB / Hiberno-English, dry and understated, third-person past.
- Vary dialogue rhythm. Short, witty exchanges are useful but should not dominate every conversation; let dialogue breathe when characters need to explain, hesitate, disagree or think something through.
- Keep character knowledge distinct. Mrs Kavanagh's expertise is accounting and small-business administration, not INTEGRAL. Ines knows more about the framework but is fallible and still learning how it works in practice.
- Let people discover answers together. Do not make one character the automatic source of every solution.
- Keep participation genuinely voluntary. Do not introduce routine household rounds, unsolicited welfare visits or checks on people who have not asked for help. Characters may offer help in conversation, but the other person must be free to decline; silence is not consent or evidence that everything is fine. Build feedback from voluntary reports, work people have chosen to do and reviews of outcomes.
- No new exclamation marks in narration. Show the system in use; do not explain it at length.
- When using INTEGRAL concepts, follow editorial/INTEGRAL_IN_STORY.md and distinguish the framework as described there from the village's partial, existing arrangements. Do not silently turn the Board into a complete CDS, the Notebook into a complete OAD library, or the Ledger into the full ITC model.

## Protected canon
Do not alter without explicit author approval:
- The one-way valve rule: credits are not money and cannot convert to euros.
- Hob's established reservations and his decision to sign in chapter ten.
- Pennyfeather's finding: "It is a shed."
- The prologue and epilogue framing.
- Open threads and unresolved decisions recorded in STORY.md.

## Build and verification
After editing story content, run: python3 tools/build.py
This rebuilds index.html from template.html and the ordered fragments.
For prose-only tasks, do not modify the template, CSS or JavaScript.
For website tasks, edit template.html, then rebuild.
Do not run old tools/split.py or tools/reassemble.py; they belong to the previous lossy Markdown workflow.

## Before finishing
- Confirm only requested source fragments changed.
- Run the build.
- Check generated HTML contains all chapter section IDs.
- Report changed files and continuity implications.
- Add a concise CHANGELOG.md entry for substantive story changes.
