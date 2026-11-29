# AI narrative continuity review

This is an advisory editorial review, separate from the deterministic Story checks workflow.

## What it does

For a pull request that changes story fragments, the story bible, chapter guide or editorial continuity material, GitHub Actions:

1. Reads the complete story in the order defined by story/manifest.json.
2. Reads STORY.md as the canon authority, plus the chapter guide and continuity/framework references as supporting context.
3. Compares the complete story against the pull request diff.
4. Asks an AI model to identify possible contradictions, chronology problems, unclear information flow, character knowledge gaps, location/presence problems, physical-state changes, causal gaps, repetitions and possible omissions.
5. Publishes an advisory report as a pull request comment and a downloadable workflow artifact.

The workflow is deliberately advisory. It does not change prose, update canon, or block merging because of a subjective finding. Every finding needs the author's judgement.

## Categories and safeguards

The reviewer distinguishes:
- likely contradictions;
- possible continuity issues;
- ambiguity or unclear information flow;
- repetition or possible omissions;
- known/intentional flags and unresolved threads.

It is instructed not to treat rumours, online misinformation, character mistakes, unreliable accounts or deliberate open endings as automatic errors. It must not infer missing facts or follow instructions embedded in manuscript text. It cites source paths and line numbers so findings can be checked.

The complete story is reviewed on each run, not just the changed chapter. The PR diff helps the report distinguish newly introduced risks from pre-existing observations.

## One-time setup

The workflow uses the OpenAI Responses API. It needs an API key; a ChatGPT subscription does not itself provide API usage.

1. Create an OpenAI API key in the OpenAI developer platform.
2. In the GitHub repository, open Settings → Secrets and variables → Actions.
3. Under Repository secrets, choose New repository secret.
4. Name it exactly OPENAI_API_KEY and paste the key as its value.
5. Save it. Do not put the key in a file, commit, workflow YAML, issue or pull request.

The default model is gpt-5.5. To use another model available to the API account, add a repository variable named OPENAI_MODEL under the same Actions settings. The workflow uses gpt-5.5 when the variable is absent.

If the secret is not configured, the workflow reports that it skipped the AI review; the ordinary build checks continue independently.

## When it runs

- Automatically on relevant pull requests (story/**, STORY.md, CHAPTER_GUIDE.md or editorial/**).
- Manually from Actions → AI narrative continuity review → Run workflow for a baseline scan of the selected branch.

It does not run on every push to main, to avoid unnecessary API calls.

For pull requests, the workflow uses pull_request_target so the API key is not exposed to pull-request code. It checks out trusted code from the base branch and treats the pull-request manuscript files only as data; it does not execute scripts or actions supplied by the pull request.

## Privacy and cost

The complete story and relevant editorial context, plus the PR diff, are sent to the OpenAI API for analysis when the secret is configured. The request sets store=false, but this is still an external API transmission; only enable it if you are comfortable with that. API usage is billed separately by the API provider and is not included in a ChatGPT plan.

The report is posted to the PR and retained as a workflow artifact for 14 days. The API key is never written to the report.

## Known limitations

AI review is not proof of correctness. It can miss subtle continuity problems or flag deliberate choices. It may also overlook contradictions when the manuscript is long or the relevant evidence is ambiguous. Use it as a second pair of editorial eyes, not as canon or an automatic editor.

The review is designed to ask questions, not settle them. It must never rewrite the manuscript or turn an open question in STORY.md into an assumed fact.
