---
name: explore
description: "Throughline S3-explore: Benchmark comparable products, then generate several genuinely different concept directions and new ideas from approved insights and requirements."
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
1. **Benchmark first.** Write `03-concepts/benchmark.md` before any direction. At least three comparable products:
   direct competitors and at least one analogue from another domain that solves the same user problem (for a
   transit alert, for example a flight or parcel-tracking app). For each: what it does for the problem, the
   pattern worth borrowing, what to avoid, and the source. `workbench.benchmark`: `web` (default) = public pages
   found with generic search terms, each with its URL and the date read; `knowledge` = from model knowledge, each
   marked "from model knowledge, not checked"; `off` = skip and say so. Close with an inspiration list: the
   patterns that answer a top insight (I- ids).
2. **New ideas.** Write `03-concepts/new-ideas.md`: up to five mechanisms or features nobody asked for that could
   fit, N-1 to N-5. Each: what it is, the insight it serves (I- ids) or the benchmark item it comes from, why it is
   not in the brief, effort and risk in words, and whether it fits inside the brief or widens the scope. They are
   proposals: the human decides at the S4 gate which to take. Do not build them into a direction silently; a
   direction may use one only if it says so.
3. Write one file per direction: core bet, where it lives and how it is structured (its information
   architecture in a few lines: sections, the screens below them, the navigation model; for a feature, where it
   attaches to the existing navigation), key screens in words, answers to the top insights (I- ids), what it sacrifices, riskiest assumption.
4. Check the directions differ in their core bet; replace any that only differ in layout. Name the benchmark
   patterns each direction borrows.
5. Follow `workbench.explore_in` in `method.config.yaml`: `text` = written concepts only; `code-sketch` = also one
   rough single-file HTML screen per direction in `03-concepts/sketches/` using the design system's look;
   `figma` / `claude-design` = written concepts plus a frame brief per direction, which the main session turns
   into frames with the connected tool (you have no connector tools).

## Outputs
`03-concepts/benchmark.md`, `03-concepts/new-ideas.md`, `03-concepts/concept-<letter>.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
At least three benchmark products with sources (or the reason there are none); new ideas listed as proposals;
N directions with distinct bets, all requirements addressed or explicitly traded off.

## Review page
In `review.json`, use: `cards` for the benchmark (one per product, tagged by what it is borrowed for, with its
source); `compare` with one item per direction (summary, for, against); `cards` for the new ideas tagged in / out
of the brief; `flow` for each direction's main path if it helps. No gate.

## Human gate (handled by the main session, not by you)
None here; the direction and the new ideas are decided at S4.
