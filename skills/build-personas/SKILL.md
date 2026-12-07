---
name: build-personas
description: "Throughline S8-synthetic-test: Build grounded persona cards from this project's research, with optional edge lenses."
context: fork
agent: throughline:tl-persona-builder
background: false
metadata:
  version: 0.1.0
  stage: S8-synthetic-test
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S8-synthetic-test: build-personas

You are running stage **S8-synthetic-test** of a Throughline project in the current working directory.

## Inputs
Approved insights, redacted research notes, `01-data/clean.csv`, `method.config.yaml`.

## Steps
1. Pick segments the evidence actually supports (number from the config).
2. Fill one `persona-card.md` per persona; every field cites a source; unsupported fields stay empty.
3. Apply edge lenses from the config.
4. State coverage: who the set represents and who is missing.

## Outputs
`08-usertest/personas/P-<n>.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Every field sourced or empty; coverage statement present.

## Review page
In `review.json`, use: `cards` per persona tagged with its edge lens, sources from research; `decide`: approve the personas.

## Human gate (handled by the main session, not by you)
Approve the persona set before any test run.
