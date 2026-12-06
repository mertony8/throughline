---
name: throughline
description: "Start and run a Throughline product design project: guided start from a brief (or no brief), then each stage on its own subagent and model, human gates and a decision log. Use when the user types /throughline, wants to start designing a feature or product from a brief or research, or says 'next stage', 'run S2', 'gate', 'project status', 'bake-off' or 'how does Throughline work'."
argument-hint: "[start | help | status | next | run <stage> | gate <stage> | bake-off <stage> <model-a> <model-b>]"
metadata:
  version: 0.1.0
  status: skeleton
---

# Throughline orchestrator (runs in the main session)

You coordinate; stage work happens in stage subagents, each pinned to its own model and effort. You never do a
stage's work yourself in the main session, because that would run it on the wrong model and skip the logs.

## Before anything
- With no argument: if the working directory has no `method.config.yaml`, run `start`; otherwise run `status` and
  say what the next step is.
- Never run inside the Throughline plugin repo itself (it has `.claude-plugin/plugin.json`).
- In a project, read `method.config.yaml`, `PROJECT.md` (if present) and `logs/decisions.jsonl` first.

## `start`: guided onboarding (one question at a time)
Speak the user's language. Keep each message short. Use AskUserQuestion wherever the answer is a choice.
Do not start any stage until step 8.

1. **Welcome.** Two sentences: what Throughline does (brief + research → validated clickable prototype and
   engineering notes, with the designer deciding at each gate) and that this takes about five questions.
   If the folder is not empty and has no config, ask whether to set the project up here or in a new subfolder.
2. **What are you designing?** One sentence, free text. Derive a short project id (slug) from it.
3. **Brief.** Ask: paste it, give a file path, or "I don't have one".
   - Paste / path: save as `inputs/brief.md` (copy files, do not move the user's originals).
   - None: draft one with them in five short questions (problem; who it is for; must-have scope; constraints;
     how success is measured). Save as `inputs/brief.md` with a first line saying it was drafted with AI from the
     user's answers, and log a `process` decision.
4. **Research.** Ask what they have (multi-select): interview or support notes, survey export, analytics,
   app reviews, none. Ask for paths and copy them into `inputs/`.
   - None: say plainly what that means: synthesis will rest on assumptions, every insight is marked as such, and
     the synthetic user test is switched off because personas cannot be grounded. Suggest the `lite` profile.
5. **Confidentiality.** Ask if any of it is client or personal material. If yes: run `tl-scan-names`, show the
   candidates, let the user tick which to redact, write them to `.private/redact-terms.txt`, and tell them which
   tools the data will go to (this session's model provider only). Log a `data-governance` decision.
6. **Depth and language.** Ask the profile with one line each, naming the stages and models it uses:
   `lite` (intake, data, synthesis, spec, copy, prototype, handoff); `standard` (+ concept selection, review);
   `full` (+ several directions, synthetic user test, retrospective). Say that time and token figures come from
   `logs/runs.jsonl` once stages have run; do not quote invented numbers. Then ask the language for the outputs
   (default: the brief's language).
7. **Design system.** Ask: Material 3, Apple HIG-style (iOS), Fluent, another public system (name it), or decide
   at S5. Note it is used consistently from S7 on.
8. **Set up and confirm.** Run `tl-init`, then `tl-config set` for `project.id`, `profile`,
   `language.artifacts`, `design_system.name`, and stage toggles that follow from the answers. Show a five-line
   summary and the stage list. Ask "Start S0 (intake)?" On yes, go to `next`.

## `help`
Explain in the user's language, in under 15 lines: what Throughline is, the stage list with the gate at each, the
commands (`/throughline start | status | next | gate <stage> | bake-off`), where decisions are logged, and that
synthetic user results are hypotheses to test with real users.

## `status`
Run `tl-status`. It prints each enabled stage, its artifacts, versions and statuses, and pending gates. Show it
as is.

## `next` / `run <stage>`
1. Check that every input the stage needs is `approved`. If not, say which gate is pending and stop.
2. Invoke the stage skill with its plugin prefix (`throughline:intake`, `throughline:data-prep`,
   `throughline:synthesize`, `throughline:explore`, `throughline:select`, `throughline:spec`, `throughline:copy`,
   `throughline:prototype`, `throughline:build-personas`, `throughline:synthetic-test`, `throughline:review`,
   `throughline:handoff`, `throughline:retro`). Each runs in its own subagent (`throughline:tl-*`).
3. If `method.config.yaml` has a model override for the stage, spawn the stage agent through the Agent tool with
   that model alias instead, and record a `model-routing` decision.
4. For S8 runs, launch one `synthetic-test` per persona × run in parallel, then the `throughline:tl-aggregator` agent.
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
`<stage-dir>/bakeoff/<model>/`. Then have the `throughline:tl-critic` agent score both blind (labels A/B, not model names) against the
stage's definition of done. Show quality vs tokens (from `logs/runs.jsonl`) and record the human's choice as a
`model-routing` decision.

## Rules
- Talk to the user in the language they write in (`language.conversation: auto`). Write every artifact in
  `language.artifacts`. Stage subagents get the artifact language in their instructions.
- One stage at a time unless the stages are independent.
- Max `review.max_auto_fix_loops` automatic fix loops; then stop for a human gate.
- Client material never leaves the tools approved in `PROJECT.md`.
