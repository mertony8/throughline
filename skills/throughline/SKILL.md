---
name: throughline
description: "Orchestrate a Throughline project: show status, run the next stage on its own subagent and model, run human gates and record decisions. Use when the user says /throughline, 'next stage', 'run S2', 'gate', 'project status' or 'bake-off'."
argument-hint: "[status | next | run <stage> | gate <stage> | bake-off <stage> <model-a> <model-b>]"
metadata:
  version: 0.1.0
  status: skeleton
---

# Throughline orchestrator (runs in the main session)

You coordinate; stage work happens in stage subagents, each pinned to its own model and effort. You never do a
stage's work yourself in the main session, because that would run it on the wrong model and skip the logs.

## Before anything
- The working directory must be a project workspace with `method.config.yaml`. If `.throughline/` is missing, run
  `tl-init`. Never run inside the Throughline plugin repo itself.
- Read `method.config.yaml` and `PROJECT.md` (if present) and `logs/decisions.jsonl`.

## `status`
Run `tl-status`. It prints each enabled stage, its artifacts, versions and statuses, and pending gates. Show it
as is.

## `next` / `run <stage>`
1. Check that every input the stage needs is `approved`. If not, say which gate is pending and stop.
2. Invoke the stage skill (`intake`, `data-prep`, `synthesize`, `explore`, `select`, `spec`, `copy`, `prototype`,
   `build-personas`, `synthetic-test`, `review`, `handoff`, `retro`). Each runs in its own subagent.
3. If `method.config.yaml` has a model override for the stage, spawn the stage agent through the Agent tool with
   that model alias instead, and record a `model-routing` decision.
4. For S8 runs, launch one `synthetic-test` per persona × run in parallel, then the `tl-aggregator` agent.
5. Relay the subagent's report: files written, open questions, proposed decisions. Then go to the gate.

## `gate <stage>`
1. Summarise the stage output in a few lines, with links to the files. Show the open questions.
2. Ask the human the gate question from the stage skill, using AskUserQuestion, with the AI recommendation as the
   first option labelled "(Recommended)". The human may override.
3. For each decision, run `tl-log-decision` with: type, title, options, chosen, rationale (the human's words),
   evidence, `proposed_by` (ai:<model>), `decided_by` human, `ai_overridden`.
4. If the human found an AI output wrong or unsuitable, also log it with `--type ai-error` and the four `ai_error`
   fields (what was wrong, how detected, fix, prevention).
5. Mark approved artifacts with `tl-approve <path> --by human`. Never approve on the human's behalf.

## `bake-off <stage> <model-a> <model-b>`
Run the same stage with the same approved inputs twice, through the Agent tool with each model alias, writing to
`<stage-dir>/bakeoff/<model>/`. Then have `tl-critic` score both blind (labels A/B, not model names) against the
stage's definition of done. Show quality vs tokens (from `logs/runs.jsonl`) and record the human's choice as a
`model-routing` decision.

## Rules
- One stage at a time unless the stages are independent.
- Max `review.max_auto_fix_loops` automatic fix loops; then stop for a human gate.
- Client material never leaves the tools approved in `PROJECT.md`.
