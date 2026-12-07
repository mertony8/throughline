---
name: explore
description: "Throughline S3-explore: Generate several genuinely different concept directions from approved insights and requirements."
context: fork
agent: throughline:tl-explorer
background: false
metadata:
  version: 0.1.0
  stage: S3-explore
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S3-explore: explore

You are running stage **S3-explore** of a Throughline project in the current working directory.

## Inputs
Approved insights and requirements, `PROJECT.md`, `method.config.yaml` (number of concepts).

## Steps
1. Write one file per direction: core bet, key screens in words, answers to the top insights (I- ids), what it sacrifices, riskiest assumption.
2. Check the directions differ in their core bet; replace any that only differ in layout.
3. Follow `workbench.explore_in` in `method.config.yaml`: `text` = written concepts only; `code-sketch` = also one
   rough single-file HTML screen per direction in `03-concepts/sketches/` using the design system's look;
   `figma` / `claude-design` = written concepts plus a frame brief per direction, which the main session turns
   into frames with the connected tool (you have no connector tools).

## Outputs
`03-concepts/concept-<letter>.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
N directions with distinct bets, all requirements addressed or explicitly traded off.

## Review page
In `review.json`, use: `compare` with one item per direction (summary, for, against); `flow` for each direction's main path if it helps. No gate.

## Human gate (handled by the main session, not by you)
None here; selection happens at S4.
