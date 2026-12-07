---
name: synthetic-test
description: "Throughline S8-synthetic-test: Run one grounded persona through task scenarios in the running prototype via the browser, with think-aloud logging."
context: fork
agent: throughline:tl-persona-tester
background: false
metadata:
  version: 0.1.0
  stage: S8-synthetic-test
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S8-synthetic-test: synthetic-test

You are running stage **S8-synthetic-test** of a Throughline project in the current working directory.

## Inputs
One approved persona card, `08-usertest/tasks.md`, the preview URL.

## Steps
1. Read only your persona card and the tasks; nothing about the design rationale.
2. Do each task through the browser; log each step: see / expect / do and why / confidence 1-5.
3. Stop a task after 2 failed attempts at a step.
4. Debrief: 3 moments you would most likely give up; what would make you distrust this.

## Outputs
`08-usertest/runs/<persona>-<run>.md` (+ screenshots), each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
All tasks attempted; every step logged; debrief answered without generic praise.

## Review page
In `review.json`, use: `bars` of task success per persona; `cards` grouped by severity for findings; `callout` that results are hypotheses; `decide`: which findings to act on.

## Human gate (handled by the main session, not by you)
None per run; the aggregate report goes to the human with the S9 findings.
