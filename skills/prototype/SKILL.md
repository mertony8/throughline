---
name: prototype
description: "Throughline S7-prototype: Build the clickable prototype on the chosen design system (public, the team's own, or the new S4b visual language), with every state reachable."
context: fork
agent: throughline:tl-prototyper
background: false
metadata:
  version: 0.1.0
  stage: S7-prototype
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S7-prototype: prototype

You are running stage **S7-prototype** of a Throughline project in the current working directory.

## Inputs
Approved states, edge cases, copy deck, `PROJECT.md`, the `design_system` section of `method.config.yaml`, and
`04b-visual/visual-language.md` plus the chosen token file when the source is `new`.

## Steps
1. Read `workbench.stack`, `workbench.hosting` and `design_system` in `method.config.yaml` (accepted at the S7
   pre-flight gate). If the stack or `design_system.source` is still `decide-later`, stop and say the pre-flight
   gate is pending. Scaffold the app with that stack:
   - `public`: the design system's own components and tokens.
   - `team`: the team's package if the stack uses it; otherwise load `design_system.tokens` as CSS variables and
     style unstyled accessible components with them. Note in `07-prototype/README.md` which components are rebuilt.
   - `new`: load `design_system.tokens` (approved at S4b) as CSS variables and follow the component rules in
     `04b-visual/visual-language.md`. No colour, size or spacing value outside the token file.
2. Build the navigation and the screens as `05-spec/ia.md` lays them out, with its labels. With a new brand, use
   its logo, and with a full identity its icon set and graphic elements, instead of generic ones. Implement each state; add a state switcher for states that need data conditions. Build in the focus moves,
   announcements, names and keyboard paths the spec and the copy deck define (A-1 to A-11 in
   `.throughline/templates/accessibility.md`).
3. Load all visible strings from the copy deck by key.
4. Write `07-prototype/trace.json`: `{"states": [{"id": "ST-n", "screen": "IA-n", "route": ..., "component": ..., "r_ids": [...]}]}`, with
   `r_ids` copied from the state's `r_ids` in `05-spec/states.yaml`; run `tl-trace-check --stage prototype` (it
   compares the two sets per state).
5. Build it the way `templates/code-style.md` says: shared components with parameters, states rendered from
   data, tokens and copy keys instead of literal values, no comment that repeats the code. Run
   `tl-code-check 07-prototype`, remove the duplicated blocks it reports, and put its numbers in a `glance` tile.
6. Run the automated accessibility check (axe) on every route and fix each violation before the report; walk the
   main path by keyboard. Report the results as they are.
7. Before the report, write `07-prototype/design-check.md` as `.throughline/templates/accessibility.md` describes (all ten heuristics from `.throughline/templates/heuristics.md` and the A- items this stage owns) and run `tl-heuristic-check 07-prototype/design-check.md`.
8. Run the app locally and record the preview command. Prepare, but do not run, the deploy command for the
   chosen host: publishing needs the user's explicit yes in the main session.

## Outputs
`07-prototype/` app source, `trace.json`, `design-check.md`, preview URL, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Builds and runs; trace check passes; axe reports no violation on any route, or the report says why; the
design check reports 10/10; no off-system styling without a decision; `tl-code-check` reports no
duplicated block, or the report says why each one stays.

## Review page
In `review.json`, use: `glance`: states reachable, trace check result; `cards` per main screen or state; `decide`: what to change before review.

## Human gate (handled by the main session, not by you)
Visual and interaction review.
