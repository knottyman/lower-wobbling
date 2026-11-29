# GitHub Actions — story checks

The `Story checks` workflow runs automatically for pull requests and pushes to
`main` when story fragments, the manifest, editorial documents, website
template or build/check scripts change. It can also be started manually from
the repository's Actions tab using **Run workflow**.

## What it checks

1. Builds `index.html` from `template.html` and the ordered fragments in
   `story/manifest.json`, using the existing `tools/build.py`.
2. Confirms every manifest entry marked `chapter` has a non-empty ID.
3. Confirms chapter IDs are unique in the manifest.
4. Confirms every expected chapter section appears exactly once in the
   generated page.

Changes under `editorial/` also trigger these same build and chapter
integrity checks. This is a useful regression check alongside editorial
changes, but it does **not** lint Markdown or assess the accuracy, consistency
or quality of editorial documents themselves.

The workflow builds in GitHub's temporary runner. It does not commit or push
the generated file, edit prose, or alter canon.

## What it does not check

This is deliberately deterministic CI, not an AI editorial review. It cannot
reliably decide whether a character has changed personality, a timeline is
plausible, a story thread needs a payoff, or an INTEGRAL system is being
represented accurately. Those remain editorial checks using
`editorial/CONTINUITY_REGISTER.md`, `editorial/CONTINUITY_AUDIT.md` and
`editorial/NARRATIVE_OMISSIONS.md`.

A future AI review could be added as a separate, explicitly triggered workflow
using a model API secret. It should produce a report for human review and must
not rewrite story files or block a merge based on subjective interpretation.
