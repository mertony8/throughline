---
name: handoff
description: "Throughline S10-handoff: Assemble one-page engineering notes from approved artifacts."
context: fork
agent: throughline:tl-handoff
background: false
metadata:
  version: 0.1.0
  stage: S10-handoff
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S10-handoff: handoff

You are running stage **S10-handoff** of a Throughline project in the current working directory.

## Inputs
Approved S5-S9 artifacts, decision log, `PROJECT.md`.

## Steps
1. Sections: links, overview, states, edge cases, copy keys, interactions, accessibility, data needed, open questions, known limitations.
2. Reference ids; do not restate anything not in an approved artifact.
3. Export to PDF.

## Outputs
`10-handoff/engineering-notes.md` + PDF, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Every statement traceable to an approved artifact; fits the page budget.

## Human gate (handled by the main session, not by you)
Final read and sign-off.
