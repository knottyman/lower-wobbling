# AGENTS.md

> **MANDATORY STARTUP RULE — STORY WORK:** Before making any story changes, read `WORKFLOW.md`, `editorial/EDITORIAL_CHARTER.md`, and the relevant entries in `editorial/SCENE_EMOTIONAL_AUDIT.md`. Do not begin editing until these instructions have been consulted. Also follow the repository-specific reading sequence and checks below. If a required file or audit entry is missing or inaccessible, say so and resolve that gap before editing; do not silently proceed from memory.

 — working on The Greenhouse at Ballywobble

## Source of truth
- STORY.md is canon for plot, characters, timeline, themes and open decisions.
- CHAPTER_GUIDE.md is a navigation aid and concise chapter summary; it does not override canon.
- editorial/EDITORIAL_CHARTER.md defines the book's reader-facing purpose and the balance between INTEGRAL accuracy and village character. It is an editorial standard, not plot canon.
- editorial/SCENE_EMOTIONAL_AUDIT.md is the manuscript-wide scene inventory and emotional-continuity record. Consult relevant entries before story edits; update it when scenes are added or materially revised. It is diagnostic guidance, not canon or permission to rewrite.
- editorial/WHOLE_BOOK_REVISION_PLAN.md records the agreed revision priorities and sequence. It is a plan, not permission to change unresolved canon without author approval.
- editorial/INTEGRAL_IN_STORY.md is the framework reference for INTEGRAL principles and their possible story applications. It does not override STORY.md or establish new canon.
- editorial/INTEGRAL_TRANSITION.md records the checked transition logic and the story's current position within it.
- editorial/INTEGRAL_IDEAS_REGISTER.md is a living backlog of possible story applications and community ideas. It is not canon or permission to add every idea; use it to retain and assess possibilities without turning the novel into a catalogue. It is an editorial guardrail, not new plot canon; STORY.md remains authoritative.
- editorial/HUMAN_TRANSITION_FRAMEWORK.md guides the exploration of character experience during the transition, including livelihood, security, autonomy, interdependence, conflict and changing expectations. Its character prompts and possible storylines are exploratory only; it does not assign arcs or change canon.
- editorial/ITC_AND_WORK_RECORD_REDRAFT.md records the pre-pilot work-record mechanism and its affected scenes. Its historical description is superseded for the pilot by the integrated ITC implementation; consult editorial/BALLYWOBBLE_MVS_PILOT.md for current pilot canon.
- editorial/BOARD_AND_GAUGE.md records the approved practical implementation of the Board and annoyance gauge; STORY.md remains the concise canon authority.
- editorial/CDS_WHOLE_BOOK_AUDIT.md records the whole-book CDS assessment and author-review recommendations. It is an audit, not permission to change story canon or prose; consult it before CDS-related revisions.
- editorial/VOICE_AND_DIALOGUE_GUIDANCE.md records the agreed editorial direction for character knowledge, voice, dialogue rhythm and humour. Use it alongside STORY.md; it does not authorise changes to plot canon.
- research/ contains the author-facing evidence library: background research, source links, practical constraints and confidence notes. Research informs plausibility but does not establish story canon.
- companion/ contains reader-facing supplemental material. It should be accessible and engaging, and must remain consistent with the novel and the underlying research.
- story/manifest.json defines reading order.
- story/chapters/*.html and story/interludes/*.html are editable story source.
- template.html contains website shell, CSS, JavaScript, title block and table of contents.
- index.html is generated output. Never edit it directly.

## Token-efficient reading workflow
1. Read WORKFLOW.md first for the shared author/AI collaboration process.
2. Consult editorial/INTEGRAL_IDEAS_REGISTER.md when exploring possible community developments or retrieving a previously raised idea; treat entries as proposals, not canon.
3. Consult editorial/HUMAN_TRANSITION_FRAMEWORK.md when developing character arcs or considering the human consequences of the transition; treat it as an editorial lens, not canon.
2. Read this file.
3. Read editorial/EDITORIAL_CHARTER.md before any substantive story revision; read the relevant parts again when assessing tone, character or reader experience.
4. Read the relevant entries in editorial/SCENE_EMOTIONAL_AUDIT.md before editing a scene. If no entry exists yet, assess the scene and its neighbours, then add or propose an entry as part of the work.
4. Read editorial/WHOLE_BOOK_REVISION_PLAN.md to understand current priorities and dependencies when the task relates to the whole-book revision.
5. Read CHAPTER_GUIDE.md to locate relevant sections.
6. Read only relevant headings in STORY.md; do not load the whole bible by default.
7. Read the relevant parts of editorial/VOICE_AND_DIALOGUE_GUIDANCE.md when writing or revising character dialogue, character knowledge or humour.
8. If the task touches the INTEGRAL framework, the five systems, technology, resource coordination, transition or federation, read editorial/BALLYWOBBLE_MVS_PILOT.md plus the relevant parts of editorial/INTEGRAL_IN_STORY.md and editorial/INTEGRAL_TRANSITION.md. The pilot note defines the approved fictional implementation: a complete, integrated five-system MVS built through vertical slices, followed by real-world pilot deployment.
9. If a task depends on real-world technical, agricultural, economic, legal, environmental or historical plausibility, consult the relevant research note in research/ and verify important claims against its cited primary or authoritative sources. Do not load the whole research library by default.
10. If asked to create or revise reader-facing supplemental content, consult the matching research note and companion guidance first.
11. Read story/manifest.json to identify the target fragment and neighbours.
12. Read the target chapter and only adjacent material needed for continuity.
13. Do not read index.html for prose-editing tasks.
14. Use AI_TASK_TEMPLATE.md as the starting prompt for a focused writing task.

## Editing rules
- Work on one chapter or interlude per task unless the author explicitly asks for a broader pass.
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
- Trust the reader with characters' reservations. Do not have every villager repeatedly announce that they are not joining, signing up or being counted. Let suspicion of collective activity emerge occasionally through a remark, hesitation or choice; do not make the Shed constantly defend itself. Hob's reluctance to be placed on a standing list should remain quiet and understated. In Chapter Ten he accepts one clearly bounded maintenance task; do not turn that into a general commitment.
- No new exclamation marks in narration. Show the system in use; do not explain it at length.
- When using INTEGRAL concepts, follow editorial/INTEGRAL_IN_STORY.md and editorial/BALLYWOBBLE_MVS_PILOT.md. Distinguish the village's pre-pilot local arrangements from the operating MVS. The Board, Notebook and Rota are not themselves the complete systems; the pilot software implements all five systems at minimum functional level and connects them in real activity.
- Apply the governing test from editorial/EDITORIAL_CHARTER.md: a change must improve the credibility of the INTEGRAL model without making the village or its people less believable.
- The former personal time-credit Ledger was removed before the pilot. The pre-pilot work records remain useful historical/local records, but the pilot operates genuine minimum viable ITC connected to CDS, OAD, COS and FRS. ITCs are not money or a timebank; do not invent hour-for-hour balances, trading, minute-prices, coercive labour or access conditional on contribution. Essential goods remain universally accessible. Consult editorial/BALLYWOBBLE_MVS_PILOT.md and the checked ITC reference before changing these mechanics.
- A system should enter a scene because a human or practical need makes it useful. Do not insert terminology, software features or exposition solely to demonstrate a framework component.
- **Protect the reader's emotional bond with the village.** Before adding or revising a scene, identify whose experience carries it, what that person wants or is dealing with, what creates friction, and what changes emotionally. Let readers care about the people before asking them to care about the system. Technical accuracy never excuses a scene that reads like a training exercise.
- Every significant technical idea must earn its place by doing at least one of three things: creating a human or practical problem/conflict; revealing character or a relationship; or producing a tangible improvement in village life. If it does none, move it to unobtrusive background or the appendix.
- Do not make every scene productive or system-facing. Preserve ordinary life, social pleasure, humour, family pressures, awkwardness, quiet moments and scenes whose purpose is simply to let readers spend time with the villagers.
- Review rhythm across consecutive scenes and chapters. Avoid repeating a pattern of problem → explanation → agreement → record update. Vary emotional movement, pace, conflict, humour and outcome. Some technical scenes may be quiet, but the book as a whole must not become a sequence of demonstrations.
- For substantive story PRs, include an editorial self-review: whose emotional experience is foregrounded; what the reader gains; why any technical detail is necessary; what changes in relationships or feeling; and whether warmth, humour, character voice or ordinary village life has been weakened. This is a review aid, not a numerical score or a requirement that every scene contain overt sentiment.
- Keep ordinary village life, humour, social occasions, local businesses, family commitments and character-specific imperfections. Not every scene needs to advance the INTEGRAL thread.
- Distinguish an editorial recommendation from an approved canon change. If a proposed edit affects mechanics, money, access, consent, ownership, chronology, character motivation or an unresolved ending, explain the change and obtain author approval before treating it as canon.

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
- The euro boundary: Odd Jobs records paid work, purchases and operating costs through its euro account. Shared work records organise voluntary project tasks; they are not money, wages or a substitute for either.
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

## Scene audit and story-PR gate
- Treat editorial/SCENE_EMOTIONAL_AUDIT.md as the manuscript-wide record. The first audit is not complete until every scene in story/manifest.json reading order, including prologue, interludes and epilogue, has an entry and the whole-book rhythm review is written.
- Before changing a scene, read its audit entry and the current scene plus relevant neighbours. Protect scenes labelled Protect or Quiet / earns its place unless the author explicitly agrees a change.
- For a new scene, assess its human purpose and reader gain before drafting; after author acceptance, add its audit entry. For a materially revised scene, update its entry to reflect the revised scene.
- Every substantive story PR must list the affected audit entries, state what reader-facing purpose is served, identify strengths preserved, and note any whole-book rhythm implications. A generic statement that the scene was checked is insufficient.
- The audit is qualitative, not a score. Do not force conflict, sentiment, character change or system relevance into every scene. Its purpose is to protect variety and reader attachment, not standardise the novel.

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
Do not turn the community hall into a second headquarters. Routine meetings, work-record learning and discussions belong at Stella's or the Shed; stock checks and reserve maintenance belong in the rented storeroom.

## Private work and shared contributions
Keep the boundary clear between private services and work that builds shared node capacity:
- Work on an individual's private property is not automatically a node activity or an entry in the shared work records. If Odd Jobs undertakes it as a service, it must be scoped, priced and paid for in euros, with the income and costs recorded through the co-operative. The receipts support the co-operative's shared project funds after direct costs; do not turn members' time on such jobs into wages or shared-work entries.
- The work records cover agreed shared tasks and resources. Do not enter private paid jobs as shared-work tasks, and do not imply that a neighbour receives free private maintenance merely because the Shed exists.
- A landowner who rents land to Odd Jobs is acting as a landlord under a paid agreement. A landowner who contributes land rent-free to a shared project is contributing a resource to the node and is part of it. Do not blur that arrangement with a paid lease.

## Early story differentiation
For revisions intended to make INTEGRAL's distinctive organisation visible earlier, read `editorial/EARLY_DIFFERENTIATION_FRAMEWORK.md`. Treat it as an editorial guide, not canon or permission to remove material. Before any cut, identify the passage's plot, character, technical, economic and continuity functions and verify where each is preserved. Prefer rewriting repeated exposition into action and consequences; retain necessary costs, external-economy details, social life and unresolved threads.
