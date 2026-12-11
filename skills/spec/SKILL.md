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
1. Write `ia.md` and `ia.html` first, as `.throughline/templates/ia.md` describes: the tree of sections and screens (IA-n), the
   navigation model, the labels in the users' words and the test plan.
2. Write `flows.md` (entry points, main path, alternative paths), walking through the IA- screens.
3. Write `states.yaml`: every state ST-n with its screen (`screen: IA-n`), trigger, content, actions,
   transitions, data needed, R- ids.
4. Write `edge-cases.md`: EC-n with trigger, expected behaviour, mapped state. For each error or failure, the
   expected behaviour says how the user learns what happened and how they recover (HE-9 in
   `.throughline/templates/heuristics.md`); risky actions say how the error is prevented or undone (HE-5).
   Every state in `states.yaml` has a way back or out (HE-3).
5. Design every state with the ten heuristics and the accessibility target in mind: what the user sees about
   system status (HE-1), the way out (HE-3), consistent names and patterns (HE-4), prevention and recovery (HE-5,
   HE-9), and for each state where focus goes, what is announced and which controls it has (A-2 to A-5, A-8 to
   A-11 in `.throughline/templates/accessibility.md`).
6. Run `tl-trace-check --stage spec` and fix any requirement without a state, any state without a screen
   and any screen without a state.
7. Before the report, write `05-spec/design-check.md` as `.throughline/templates/accessibility.md` describes (all ten heuristics from `.throughline/templates/heuristics.md` and the A- items this stage owns) and run `tl-heuristic-check 05-spec/design-check.md`.

## Outputs
`05-spec/ia.md`, `05-spec/ia.html`, `05-spec/flows.md`, `05-spec/states.yaml`, `05-spec/edge-cases.md`, `05-spec/design-check.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Every screen in the tree has a state and every state a screen; every R- maps to at least one ST-; every EC- maps to a state; every error state has a recovery action; trace check
passes; the design check reports 10/10.

## Review page
In `review.json`, use: `cards` grouped by section for the information architecture (link `ia.html`);
`flow` for each main flow; `cards` grouped by flow for states; `cards` tagged high/medium/low for edge cases; `decide`: prune or add.

## Human gate (handled by the main session, not by you)
Approve the information architecture (structure, navigation model, labels); prune or add states/edge cases; record `design` decisions for non-obvious ones.
