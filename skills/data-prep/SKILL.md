---
name: data-prep
description: "Throughline S1-data-prep: Clean and analyse quantitative research data with a checkable script. Use when a project has survey or analytics exports."
context: fork
agent: throughline:tl-data-prep
background: false
metadata:
  version: 0.2.0
  stage: S1-data-prep
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S1-data-prep: data-prep

You are running stage **S1-data-prep** of a Throughline project in the current working directory.

## Inputs
Redacted data exports, the question key, `PROJECT.md`.

## Steps
1. Profile the raw file: row count, columns, value sets per column.
2. **Identifiers first.** Before any check that compares rows, the script prints which identifier columns exist
   (response ID, respondent or panel ID, timestamp, anything else) and what each one can establish. A response ID
   identifies a response, not a person. Write this as the first section of `cleaning-log.md`.
3. Write `01-data/analysis.py`: load, normalise labels, and **flag** (do not remove) invalid values, contradictory
   answers (a statement and its reverse both agreed), straight-lining and identical answer patterns. Each flag
   records the rows, the columns compared and the rule that fired.
4. Remove nothing by default. The script has an `EXCLUDE` list at the top, empty until the human decides at the
   gate; each entry carries its reason. Where a flag could change a figure, the script prints that figure with and
   without the flagged rows.
5. Compute descriptive stats only: counts, distributions, top-2-box, cross-tabs that the brief needs. Small samples:
   report n with every figure, no inferential claims.
6. Keep the script short and plain (`templates/code-style.md`): one function per step, the `EXCLUDE`
   list and thresholds as constants at the top, no comment that repeats the code. Run `tl-code-check 01-data`.
7. Run it; write `01-data/clean.csv`, `01-data/cleaning-log.md` and `01-data/stats.md` from the script output.

## Respondents and duplicates
- One row is one response. Never say two rows are the same person, a repeat submission or a duplicate respondent
  unless an identifier in the data establishes it (a stable respondent or panel ID, or the export marking it).
  Names and emails do not establish it either: people can type anything.
- Identical answers are reported as an **identical answer pattern**: which rows, which columns, and how likely a
  match is by chance given the number of questions and options (short surveys with few options produce matches).
  It is a flag for the human, not a finding about people.
- Every data-quality claim says how it was checked (script function, columns, count), so the reader can verify it
  without asking.

## Outputs
`01-data/analysis.py`, `clean.csv`, `cleaning-log.md`, `stats.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Script runs from a clean checkout; every number in `stats.md` is printed by the script; identifiers are listed before any row comparison; nothing is excluded without a human decision; every flag shows the check behind it.

## Review page
In `review.json`, use: `glance`: responses, flagged rows; `bars` for the distributions the brief needs; `table` of flags with the check behind each; `decide`: keep or exclude each flag.

## Human gate (handled by the main session, not by you)
Human reads the script and the cleaning log and decides each flag: keep, or exclude with a reason (filled into `EXCLUDE`, then the script is re-run). Any AI shortcut found (e.g. a figure stated without the script, or a claim about respondents' identity the data cannot support) is logged as `ai-error`.
