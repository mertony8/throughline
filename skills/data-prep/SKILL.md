---
name: data-prep
description: "Throughline S1-data-prep: Clean and analyse quantitative research data with a checkable script. Use when a project has survey or analytics exports."
context: fork
agent: throughline:tl-data-prep
background: false
metadata:
  version: 0.1.0
  stage: S1-data-prep
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S1-data-prep: data-prep

You are running stage **S1-data-prep** of a Throughline project in the current working directory.

## Inputs
Redacted data exports, the question key, `PROJECT.md`.

## Steps
1. Profile the raw file: row count, columns, value sets per column.
2. Write `01-data/analysis.py`: load, clean (duplicates, label normalisation, invalid values, reverse-scored pairs, straight-lining), and log every row it drops or changes with the reason.
3. Compute descriptive stats only: counts, distributions, top-2-box, cross-tabs that the brief needs. Small samples: report n with every figure, no inferential claims.
4. Run it; write `01-data/clean.csv`, `01-data/cleaning-log.md` and `01-data/stats.md` from the script output.

## Outputs
`01-data/analysis.py`, `clean.csv`, `cleaning-log.md`, `stats.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Script runs from a clean checkout; every number in `stats.md` is printed by the script; every dropped row is explained.

## Human gate (handled by the main session, not by you)
Human reads the script and the cleaning log. Any AI shortcut found (e.g. a figure stated without the script) is logged as `ai-error`.
