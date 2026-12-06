---
name: retro
description: "Throughline S11-retro: Compute time, tokens, cost and defects caught per stage and compare with a manual baseline."
context: fork
agent: throughline:tl-retro
background: false
metadata:
  version: 0.1.0
  stage: S11-retro
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S11-retro: retro

You are running stage **S11-retro** of a Throughline project in the current working directory.

## Inputs
`logs/runs.jsonl`, `logs/decisions.jsonl`, the human's manual-baseline estimate in `11-retro/baseline.md`.

## Steps
1. Run `tl-render-logs`.
2. Table per stage: wall time, tokens by model, estimated cost, decisions, AI errors caught, loops.
3. Compare with the baseline; list what the logs cannot show.

## Outputs
`11-retro/metrics.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
All figures from the logs; gaps listed.

## Human gate (handled by the main session, not by you)
None.
