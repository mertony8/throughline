---
name: select
description: "Throughline S4-select: Independently score concept directions against a rubric and gather synthetic-persona reactions, so the human can choose."
context: fork
agent: throughline:tl-critic
background: false
metadata:
  version: 0.1.0
  stage: S4-select
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S4-select: select

You are running stage **S4-select** of a Throughline project in the current working directory.

## Inputs
Approved concepts, insights, requirements, persona cards if S8 personas exist.

## Steps
1. Build the rubric from the requirements and success metrics (weights stated).
2. Score each concept with a reason and evidence ids per criterion; name the strongest objection to each.
3. Optional: ask grounded personas about past behaviour relevant to each concept (no 'would you use this').
4. Recommend one direction, or a merge, with reasons.

## Outputs
`04-selection/scorecard.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Each score has a reason and evidence; recommendation stated; the scorer is a different model from the generator.

## Review page
In `review.json`, use: `compare` with scores; `bars` of rubric scores per direction; `decide`: which direction to build.

## Human gate (handled by the main session, not by you)
**Choose the direction**. Record a `selection` decision, including `ai_overridden` when the human picks differently.
