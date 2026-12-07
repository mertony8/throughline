---
name: synthesize
description: "Throughline S2-synthesis: Turn approved data and qualitative notes into cited insights and a requirements trace. Use after data prep."
context: fork
agent: throughline:tl-synthesis
background: false
metadata:
  version: 0.1.0
  stage: S2-synthesis
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S2-synthesis: synthesize

You are running stage **S2-synthesis** of a Throughline project in the current working directory.

## Inputs
Approved `01-data/stats.md`, redacted qualitative notes, `PROJECT.md`.

## Steps
1. Extract observations with sources (quote / interview id / survey row / stats line).
2. Cluster into insights `I-n`; each states the insight, evidence, strength (how many sources, which kinds) and counter-evidence.
3. Write `requirements.yaml`: brief requirements as `R-n`, each linked to supporting and challenging insights.
4. List user wishes outside the brief as scope candidates with evidence; do not decide them.
5. Data-quality flags from S1 go under a short **Data limitations** note, worded as what the data shows ("two responses have identical answers"), never as a claim about people; no insight rests on an identity assumption.
6. Run the fidelity self-check: every quote appears verbatim in a source; every number appears in `stats.md`.

## Outputs
`02-synthesis/insights.md`, `02-synthesis/requirements.yaml`, `02-synthesis/scope-candidates.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Every insight cited; fidelity check passes; scope candidates listed with evidence.

## Review page
In `review.json`, use: `cards` grouped by strength for insights; `matrix` {auto: requirements}; `cards` tagged in/out/later for scope candidates; `decide`: one question per scope candidate.

## Human gate (handled by the main session, not by you)
**Scope decision**: in / out / later for each candidate, recorded as `scope` decisions.
