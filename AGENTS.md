# AGENTS.md — working on The Greenhouse at Ballywobble

## Source of truth
- STORY.md is canon for plot, characters, timeline, themes and open decisions.
- CHAPTER_GUIDE.md is a navigation aid and concise chapter summary; it does not override canon.
- editorial/INTEGRAL_IN_STORY.md is the framework reference for INTEGRAL principles and their possible story applications. It does not override STORY.md or establish new canon.
- editorial/INTEGRAL_TRANSITION.md records the checked transition logic and the story's current position within it. It is an editorial guardrail, not new plot canon; STORY.md remains authoritative.
- editorial/BOARD_AND_GAUGE.md records the approved practical implementation of the Board and annoyance gauge; STORY.md remains the concise canon authority.
- editorial/VOICE_AND_DIALOGUE_GUIDANCE.md records the agreed editorial direction for character knowledge, voice, dialogue rhythm and humour. Use it alongside STORY.md; it does not authorise changes to plot canon.
- research/ contains the author-facing evidence library: background research, source links, practical constraints and confidence notes. Research informs plausibility but does not establish story canon.
- companion/ contains reader-facing supplemental material. It should be accessible and engaging, and must remain consistent with the novel and the underlying research.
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
6. If the task touches the INTEGRAL framework, the five systems, technology, resource coordination, transition or federation, read the relevant parts of editorial/INTEGRAL_IN_STORY.md and editorial/INTEGRAL_TRANSITION.md. The transition note is grounded in the published white paper's transition chapter and ITC module overview; use it to distinguish Ballywobble's proto-node from later, more integrated arrangements.
7. If a task depends on real-world technical, agricultural, economic, legal, environmental or historical plausibility, consult the relevant research note in research/ and verify important claims against its cited primary or authoritative sources. Do not load the whole research library by default.
8. If asked to create or revise reader-facing supplemental content, consult the matching research note and companion guidance first.
9. Read story/manifest.json to identify the target fragment and neighbours.
10. Read the target chapter and only adjacent material needed for continuity.
11. Do not read index.html for prose-editing tasks.
12. Use AI_TASK_TEMPLATE.md as the starting prompt for a focused writing task.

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
- Trust the reader with characters' reservations. Do not have every villager repeatedly announce that they are not joining, signing up or being counted. Let suspicion of collective activity emerge occasionally through a remark, hesitation or choice; do not make the Shed constantly defend itself. Hob's reluctance to put his name in the Ledger should remain quiet and understated, with his eventual decision in Chapter Ten preserved.
- No new exclamation marks in narration. Show the system in use; do not explain it at length.
- When using INTEGRAL concepts, follow editorial/INTEGRAL_IN_STORY.md and distinguish the framework as described there from the village's partial, existing arrangements. Do not silently turn the Board into a complete CDS, the Notebook into a complete OAD library, or the Ledger into the full ITC model.

## Research and companion rules
- Keep three layers distinct: research (what reliable sources support), story canon (what happens in the novel), and reader companion (an accessible explanation for readers). Never let a research note silently change canon.
- Research notes should identify the question, summarise findings in plain language, distinguish established facts from estimates or context-dependent advice, and include dated access/review notes where useful.
- Prefer Irish sources and relevant local authorities for Irish conditions; use authoritative technical bodies, universities, peer-reviewed research and reputable specialist organisations where appropriate.
- Link to original sources, not just search-result pages. Record the title, organisation, URL and the specific point supported. Do not invent citations or imply a source says more than it does.
- Record uncertainty, regional variation, costs, labour, energy, materials, skills, seasonality and other practical limits where relevant. Avoid presenting an illustrative example as a universal rule.
- Reader companion material should not reproduce long passages from sources. Explain in original language, cite or link to further reading, and avoid presenting the fictional village as proof that a proposal will work everywhere.
- Do not publish private author notes, unresolved plot decisions or internal continuity discussions as reader-facing content unless the author explicitly approves.
- When a research finding could affect a scene, explain the implication and propose a continuity change; do not edit the chapter without author agreement.
- Research and companion work may be added without rebuilding index.html unless the website itself or generated story content is changed.

## Protected canon
Do not alter without explicit author approval:
- The one-way valve rule: credits are not money and cannot convert to euros.
- Hob's established reservations and his decision to sign in chapter ten.
- Pennyfeather's finding: "It is a shed."
- The prologue and epilogue framing.
- Open threads and unresolved decisions recorded in STORY.md.

## Build and verification
After every change to story source, run: python3 tools/build.py
This rebuilds index.html from template.html and the ordered fragments. This applies to every PR update, not just the first commit: if a story file changes in a later revision, regenerate index.html again and include the regenerated output in that same PR. Never leave the website output behind the chapter sources.

Before marking a PR ready for review, verify that index.html contains the latest changed prose and that the generated chapter sections are complete.
For prose-only tasks, do not modify the template, CSS or JavaScript.
For website tasks, edit template.html, then rebuild.
Do not run old tools/split.py or tools/reassemble.py; they belong to the previous lossy Markdown workflow.

## Before finishing
- Confirm only requested source fragments changed.
- Run the build.
- Check generated HTML contains all chapter section IDs.
- Report changed files and continuity implications.
- Add a concise CHANGELOG.md entry for substantive story changes or meaningful project-structure changes.


## Community spaces and hall use
Keep the purposes of the village's spaces distinct:
- The Shed is the workshop, tool library and place for practical work.
- Stella's is the ordinary place for conversations, social gatherings and group discussions.
- The community hall storeroom is rented by Odd Jobs from the parish and used for the food reserve only. The rent is paid in euros and must remain visible as an operating cost.
- Renting the storeroom does not grant use of the main hall. Any larger event there needs a separate booking and payment; the storm gathering is a one-off, not a regular meeting pattern.
Do not turn the community hall into a second headquarters. Routine meetings, Ledger learning and discussions belong at Stella's or the Shed; stock checks and reserve maintenance belong in the rented storeroom.


## Private work and shared contributions
Keep the boundary clear between private services and work that builds shared node capacity:
- Work on an individual's private property is not automatically a node activity or a Ledger contribution. If Odd Jobs undertakes it as a service, it must be scoped, priced and paid for in euros, with the income and costs recorded through the co-operative. The receipts support the co-operative's shared project funds after direct costs; do not turn members' time on such jobs into wages or Ledger credits.
- The Ledger records voluntary contributions to shared work and resources. Do not enter private paid jobs as time credits, and do not imply that a neighbour receives free private maintenance merely because the Shed exists.
- A landowner who rents land to Odd Jobs is acting as a landlord under a paid agreement. A landowner who contributes land rent-free to a shared project is contributing a resource to the node and is part of it. Do not blur that arrangement with a paid lease.
