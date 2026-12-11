---
name: retro
description: "Throughline S11-retro: Compute time, tokens, cost and defects caught per stage and compare with a manual baseline."
context: fork
agent: throughline:tl-retro
background: false
metadata:
  version: 0.2.0
  stage: S11-retro
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S11-retro: retro

You are running stage **S11-retro** of a Throughline project in the current working directory.

## Inputs
`logs/runs.jsonl`, `logs/decisions.jsonl`, `logs/activity.jsonl`, `logs/clock.jsonl` (if used), the human's manual baseline in `inputs/baseline.md` (written at
onboarding, before any AI output), the approved artifacts of the stages that ran.

## Steps
1. Run `tl-log-run --backfill` (adds any run the hook missed), then `tl-render-logs` and `tl-time` (writes `logs/TIME.md`; `tl-time --json` for the figures).
2. Table per stage: **active time** from `tl-time`, split into AI runs and human and main session; tokens by model,
   estimated cost, decisions, AI errors caught, loops, and S9 findings by the stage they escaped from. Never use the calendar span (first to last timestamp) as the
   time a stage took: it includes nights and breaks. Say how many breaks were left out and the threshold used.
3. Compare with the baseline: active time per phase against the baseline hours (the baseline is an estimate, the
   active time a measurement: say so), and what the workflow made possible that the baseline would cut
   (for example number of directions explored, edge cases catalogued, checks run). List what the logs cannot show, starting with the
   limits `tl-time` prints. If the manual clock was used, show both figures and the difference.
4. Write a walkthrough outline for a short video or review call (about 5 minutes), each item naming the file to
   show on screen: the problem and the deliverables; the workflow on `STATUS.html`; one gate where the human
   decided, preferably one where the AI proposal was overridden (D- id); one AI error caught and how it was found
   (from the `ai-error` decisions; if none was logged, say so and never invent one); model routing and cost
   (`logs/RUNS.md`); the prototype state by state; the comparison with the baseline and what stays human.

## Outputs
`11-retro/metrics.md` and `11-retro/walkthrough-outline.md`, each with the frontmatter from
`.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
All figures from the logs; gaps listed; every walkthrough item points to a real file or log entry.

## Review page
In `review.json`, use: `bars` of active time per phase against the baseline hours (source `logs/TIME.md`); `table` of AI errors caught; no gate.

## Human gate (handled by the main session, not by you)
None.
