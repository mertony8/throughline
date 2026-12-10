---
name: copy
description: "Throughline S6-copy: Write the copy deck keyed to states, including accessible names."
context: fork
agent: throughline:tl-copywriter
background: false
metadata:
  version: 0.1.0
  stage: S6-copy
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S6-copy: copy

You are running stage **S6-copy** of a Throughline project in the current working directory.

## Inputs
Approved `states.yaml`, `edge-cases.md`, insights, `PROJECT.md`.

## Steps
1. Write `copy-deck.yaml`: key C-n, state ids, text, accessible name if a control, notes on variables. Use the
   user's words from the research, not system terms (HE-2 in `.throughline/templates/heuristics.md`). Every error
   message says what happened, why when known, and what to do next (HE-9). A term, rule or number a user may not
   know gets a short explanation where it appears (HE-10).
2. Run `tl-trace-check --stage copy`: every state has its copy.

## Outputs
`06-copy/copy-deck.yaml`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Every state has copy; no string claims what the system cannot know; every error message has a next step; trace
check passes.

## Review page
In `review.json`, use: `table` state to key copy; `callout` for tone; `cards` for messages that carry risk (errors, uncertainty); `decide`: approve tone.

## Human gate (handled by the main session, not by you)
Tone and accuracy sign-off.
