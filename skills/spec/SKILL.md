---
name: spec
description: "Throughline S5-spec: Write the flow map, state model and edge-case catalogue for the chosen direction."
context: fork
agent: throughline:tl-spec
background: false
metadata:
  version: 0.1.0
  stage: S5-spec
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S5-spec: spec

You are running stage **S5-spec** of a Throughline project in the current working directory.

## Inputs
The selected concept, requirements, insights, `PROJECT.md` constraints.

## Steps
1. Write `flows.md` (entry points, main path, alternative paths).
2. Write `states.yaml`: every state ST-n with trigger, content, actions, transitions, data needed, R- ids.
3. Write `edge-cases.md`: EC-n with trigger, expected behaviour, mapped state. For each error or failure, the
   expected behaviour says how the user learns what happened and how they recover (HE-9 in
   `.throughline/templates/heuristics.md`); risky actions say how the error is prevented or undone (HE-5).
   Every state in `states.yaml` has a way back or out (HE-3).
4. Run `tl-trace-check --stage spec` and fix any requirement without a state.

## Outputs
`05-spec/flows.md`, `05-spec/states.yaml`, `05-spec/edge-cases.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Every R- maps to at least one ST-; every EC- maps to a state; every error state has a recovery action; trace check
passes.

## Review page
In `review.json`, use: `flow` for each main flow; `cards` grouped by flow for states; `cards` tagged high/medium/low for edge cases; `decide`: prune or add.

## Human gate (handled by the main session, not by you)
Prune or add states/edge cases; record `design` decisions for non-obvious ones.
