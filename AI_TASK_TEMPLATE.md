# AI writing task template

Copy this prompt into your coding/writing agent and fill in the square-bracketed
parts. Give the agent only the files it needs.

---

You are helping edit The Greenhouse at Ballywobble.

## Task
[Describe one specific change or question. Name the chapter and the desired outcome.]

## Files to read
- AGENTS.md
- CHAPTER_GUIDE.md
- editorial/SCENE_EMOTIONAL_AUDIT.md: read the entries for the target scene and nearby scenes; if an entry is missing, assess and add/propose one
- editorial/VOICE_AND_DIALOGUE_GUIDANCE.md for character voice, dialogue or humour work
- editorial/INTEGRAL_IN_STORY.md when the task involves INTEGRAL systems, technology, resource coordination or federation
- Only the relevant headings from STORY.md: [list headings]
- Target fragment: [path, e.g. story/chapters/06-first-winter.html]
- Adjacent fragment(s), only if needed: [paths]

Do not read index.html for a prose task. It is generated output.

## Rules
- Treat STORY.md as canon. If the request appears to conflict with it, stop
  and explain the conflict before editing.
- Preserve the established voice: dry, warm, understated, third-person past,
  en-GB / Hiberno-English.
- Do not turn the story into a manifesto, explain its ideas in lectures, or
  make the village into a collection of caricatures.
- Keep character knowledge distinct: Mrs Kavanagh is experienced in accounting
  and small-business administration, not INTEGRAL; Ines knows more about the
  framework but is fallible and still learning in practice.
- Vary dialogue rhythm. Short exchanges and dry wit are welcome, but do not
  compress every conversation into polished one-liners. Let people explain,
  hesitate, disagree, misunderstand and change their minds where the scene
  needs it.
- Let answers emerge through different characters' experience rather than
  making one person the automatic expert on every problem.
- When using INTEGRAL concepts, distinguish the framework described in
  editorial/INTEGRAL_IN_STORY.md from the village's existing partial
  arrangements. STORY.md remains canon; do not silently retrofit the full
  CDS, OAD, ITC, COS or FRS onto an established story mechanism.
- Preserve unresolved threads. Do not invent a resolution without asking.
- Protect the reader's emotional bond with Ballywobble. The scene must work as human storytelling, not merely as a demonstration of an INTEGRAL concept.
- Before drafting or revising, state briefly whose experience carries the scene, what they want or are under pressure from, what creates friction, and what changes emotionally or relationally. If there is no meaningful change, explain why the scene is still worth keeping.
- Every significant technical detail must create a problem/conflict, reveal character/relationships, or produce a tangible improvement. Remove or background details that do none of these.
- Preserve ordinary village life and allow scenes to exist for humour, companionship, family pressures, celebration, awkwardness or quiet character moments. Not every scene needs to advance the systems thread.
- Check the sequence of surrounding scenes for repetition. Avoid turning chapters into a chain of technical demonstrations with the same problem/explanation/agreement/record pattern.
- Treat the scene audit as a live record, not a score. Protect scenes already labelled Protect or Quiet / earns its place unless the author agrees otherwise. Do not manufacture conflict or sentiment in quiet scenes.
- Change only the requested fragment. Do not rewrite neighbouring chapters
  for convenience.
- Preserve the existing HTML structure, IDs, classes, figures, links and
  emphasis unless the task specifically asks for a structural change.

## Before editing
1. Briefly state your understanding of the requested change.
2. Identify any canon or continuity risks.
3. If an essential detail is missing, ask one focused question. Otherwise proceed.

## Editorial self-review
1. Whose emotional experience is foregrounded, and what does the reader learn or feel about them?
2. What human want, pressure, conflict or relationship gives the scene life?
3. Why is each technical detail necessary, and what does it do for the story?
4. Does the scene preserve the established warmth, humour, voice and ordinary life?
5. Does it repeat the rhythm of nearby scenes, and if so, is that repetition intentional?
6. What has changed emotionally, practically or relationally by the end?
7. Which scene-audit entry does this affect, and how should that entry be updated? What nearby scenes or whole-book rhythm might be affected?

This is a qualitative review, not a score. A quiet scene need not contain overt conflict or sentiment, but it should earn its place in the reader's experience of the village.

## After editing
1. Summarise what changed and why.
2. List any continuity implications or open questions.
3. Show the diff or the changed passage; do not paste the entire chapter unless asked.
4. Do not edit index.html by hand. Rebuild it with python3 tools/build.py
   after the source edit, then check the generated page and chapter IDs.
5. Report exactly which files changed.

## Suggested task shapes
- Development: “Find the weakest point in chapter [N]. Suggest three possible
  improvements, but do not edit yet.”
- Line edit: “Tighten this passage while preserving its meaning, voice and
  characterisation. Make the smallest useful changes.”
- Continuity check: “Check chapter [N] against the relevant canon and adjacent
  chapters. Report contradictions; do not fix them.”
- New scene: “Propose a scene that advances [character/plot function]. Give
  me an outline first; do not draft until I approve it.”
