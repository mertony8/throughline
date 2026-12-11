---
name: handoff
description: "Throughline S10-handoff: Assemble the engineering notes and the output package the user chose (presentation, service blueprint, Figma handoff) from approved artifacts."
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
Approved S5-S9 artifacts, decision log, `PROJECT.md`, the `handoff` section of `method.config.yaml`,
`inputs/deliverables.md` if present, `inputs/package.md` (the output package chosen before this stage),
`07-prototype/trace.json` (`preview_url`, `design_file`), `logs/RUNS.md`.

## Steps
1. Run `tl-render-logs` so `logs/DECISIONS.md` and `logs/RUNS.md` are current.
2. Open the document with the links in `handoff.links_first`, in that order: the prototype from `preview_url`, the
   design file from `design_file`, anything else the deliverables name. Write `[LINK NEEDED: <name>]` for a link
   that is not known yet; never invent one.
3. Group the open questions by who can answer them: clarify with users, with stakeholders, within the team;
   keep each question's id and the stage it came from.
4. Sections, within `handoff.page_budget`: overview, information architecture (the tree and navigation, link
   to `05-spec/ia.html`), states, edge cases, copy keys, interactions,
   accessibility (the target, the laws it covers, and what is left to the client's legal review), data needed,
   open questions, known limitations. Reference ids; do not restate anything that is
   not in an approved artifact. Follow any rule in `inputs/deliverables.md`.
5. If `handoff.ai_statement` is on, add a final section "AI use and data handling" (it may take one more page):
   tools and models used per stage (from `logs/RUNS.md`), what was kept out of consumer AI tools and why (from the
   `data-governance` decisions; give counts of redacted terms, never the terms), AI errors caught (the
   `ai-error` decisions by id: what was wrong and how it was found), and what stayed a human decision (the gates).
   Only facts from the logs.
6. The rest of the package in `inputs/package.md`, each from approved artifacts only:
   - *Presentation*: the chosen sections, as `.throughline/templates/deck.md` describes, into `10-handoff/deck/`,
     fitted to the length the user gave.
   - *Service blueprint*: `10-handoff/service-blueprint.md` and `.html`, as `.throughline/templates/service-blueprint.md`
     describes.
   - *Figma handoff*: `10-handoff/figma-handoff.md`, the Handoff page content per screen and the checklist from
     `.throughline/templates/figma.md`, for the main session to apply in Figma.
7. Do not export: the main session exports each item after the gate.

## Outputs
`10-handoff/engineering-notes.md` and the chosen package items (`deck/deck.html`, `service-blueprint.md` and
`.html`, `figma-handoff.md`), each Markdown file with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Every statement traceable to an approved artifact or a log; links first; fits the page budget; every package
item the user chose exists, every figure on a slide has its source, every blueprint cell cites an id.

## Review page
In `review.json`, use: `glance`: pages against the budget, links filled; `callout` for anything missing; `cards` for each package item
(what it holds, its file); `decide`: sign-off.

## Human gate (handled by the main session, not by you)
Final read and sign-off.
