---
name: intake
description: "Throughline S0-intake: Start a project: classify inputs, set data rules, write PROJECT.md and the scope boundaries. Use at the start of a new brief."
context: fork
agent: throughline:tl-intake
background: false
metadata:
  version: 0.1.0
  stage: S0-intake
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S0-intake: intake

You are running stage **S0-intake** of a Throughline project in the current working directory.

## Inputs
Raw inputs in `inputs/` (brief, research notes, data exports), `method.config.yaml`.

## Steps
1. Run `tl-init` if `.throughline/` does not exist yet.
2. List every input file with a classification (confidential / internal / public) and which approved tools may receive it.
3. Run `tl-redact` with the project's redaction list; work from the redacted copies in `inputs/redacted/` from now on.
4. Write `PROJECT.md` from `.throughline/templates/PROJECT.template.md`: problem, users, must-have scope, out of scope, constraints, success metrics, design system, data rules, open questions.
5. Note anything in the inputs that contradicts itself or points to a missing file.

## Outputs
`00-intake/intake.md`, `PROJECT.md`, `inputs/redacted/`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Every input classified; every brief requirement listed; every out-of-scope item has a reason; open questions listed.

## Review page
In `review.json`, use: `glance`: inputs and what was redacted; `cards` grouped by tag for data rules and scope boundaries; `decide`: approve the data rules.

## Human gate (handled by the main session, not by you)
Approve data rules and PROJECT.md. Record a `data-governance` decision.
