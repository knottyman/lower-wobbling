# GitHub Actions — story checks

The repository has two separate workflows:

- Story checks runs deterministic build and chapter-integrity checks on relevant pull requests and pushes to main. It can also be started manually.
- AI narrative continuity review reads the complete story and supporting continuity references, compares them with the pull request changes, and produces an advisory editorial report. See AI_CONTINUITY_REVIEW.md for setup, privacy, cost and limitations.

## What Story checks does

1. Builds index.html from template.html and the ordered fragments in story/manifest.json, using the existing tools/build.py.
2. Confirms every manifest entry marked chapter has a non-empty ID.
3. Confirms chapter IDs are unique in the manifest.
4. Confirms every expected chapter section appears exactly once in the generated page.

Changes under editorial/ also trigger these same build and chapter integrity checks. The workflow builds in GitHub's temporary runner. It does not commit or push the generated file, edit prose, or alter canon.

## What the AI review does

The AI review is deliberately separate from the build check. It looks for possible contradictions, unclear information flow, timeline and location problems, character knowledge gaps, physical continuity, causality, repeated passages and possible omissions. It reads the whole story rather than only the changed fragment, then reports findings for author review.

It is advisory only. It does not edit story files or block a merge based on subjective interpretation. It requires the repository secret OPENAI_API_KEY; if the secret is absent, the AI review is skipped and the ordinary Story checks remain unaffected.

The complete manuscript and selected editorial references are sent to the OpenAI API when the review runs. API usage is billed separately from a ChatGPT subscription. See AI_CONTINUITY_REVIEW.md before enabling it.
