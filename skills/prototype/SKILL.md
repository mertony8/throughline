---
name: prototype
description: "Throughline S7-prototype: Build the clickable prototype on the chosen public design system, with every state reachable."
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
Approved states, edge cases, copy deck, `PROJECT.md` (design system).

## Steps
1. Read `workbench.stack` and `workbench.hosting` in `method.config.yaml` (accepted at the S7 pre-flight gate). If the
   stack is still `decide-later`, stop and say the pre-flight gate is pending. Scaffold the app with that stack and
   the design system's own components and tokens.
2. Implement each state; add a state switcher for states that need data conditions.
3. Load all visible strings from the copy deck by key.
4. Write `07-prototype/trace.json` (state -> route/component); run `tl-trace-check --stage prototype`.
5. Run the app locally and record the preview command. Prepare, but do not run, the deploy command for the
   chosen host: publishing needs the user's explicit yes in the main session.

## Outputs
`07-prototype/` app source, `trace.json`, preview URL, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Builds and runs; trace check passes; no off-system styling without a decision.

## Human gate (handled by the main session, not by you)
Visual and interaction review.
