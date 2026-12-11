---
name: review
description: "Throughline S9-review: Review the prototype: requirement trace first, then automated accessibility and a review against Nielsen's ten heuristics with a coverage table; output graded findings."
context: fork
agent: throughline:tl-reviewer
background: false
metadata:
  version: 0.1.0
  stage: S9-review
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S9-review: review

You are running stage **S9-review** of a Throughline project in the current working directory.

## Inputs
Prototype, trace.json, approved S2-S6 artifacts, S8 aggregate if present.

## Steps
1. Run `tl-trace-check` (all stages) and report as is.
2. Run the automated accessibility check against the preview and report as is. Check against the target in
   `PROJECT.md`; add a short compliance table: each law in `review.accessibility_laws`, its standard, and whether
   any open finding breaks it.
3. Heuristic review per state against all ten heuristics in `.throughline/templates/heuristics.md` (Nielsen's
   ten, HE-1 to HE-10); cross-reference S8 findings. Write the coverage table: every heuristic has a row, marked
   checked, with its F- ids or, when there is no finding, the ST- ids looked at and what was seen. Each finding
   names its HE- ids in its criterion line. Run `tl-heuristic-check 09-review/findings.md` and report it as is.
   Check the structure against `05-spec/ia.md`: labels (HE-2), grouping and one name per thing (HE-4), depth
   and recognition (HE-6), and a way back from every screen (HE-3).
4. Code quality: run `tl-code-check 07-prototype` and report its numbers as is. Each duplicated block, a comment
   share over 10%, literal colours or strings that bypass the tokens or the copy deck, and commented-out code is
   a finding (usually P2-P3; P1 when it makes a state or string drift from the spec).
5. Write findings F-n with evidence, severity P0-P3, affected ids (R-, ST-, HE-, A-), proposed fix, and
   `Escaped from:` the stage whose design check should have caught it (S5, S6 or S7), with what its
   `design-check.md` said about that row.

## Outputs
`09-review/findings.md`, each with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
Checks ran and are reported verbatim; every finding has evidence and severity; `tl-heuristic-check` reports 10/10
with no problems.

## Review page
In `review.json`, use: `glance`: findings by severity, trace gaps, heuristic coverage (n/10 from `tl-heuristic-check`); `bars`: findings per heuristic and findings per stage they escaped from; `cards` grouped by severity; `decide`: accept, fix or defer.

## Re-review after a fix round
When the gate sends findings back for fixing, the fix round ends with this stage again on the new version, not with
the fixer's own change table: re-run `tl-trace-check` and the accessibility check, and mark each earlier finding
`closed` (with the evidence that shows it), `still open` or `regressed`. Update the coverage table and run `tl-heuristic-check` again. Write it as the next version of
`09-review/findings.md`. A finding is closed only by this re-review.

## Human gate (handled by the main session, not by you)
Accept / fix / defer each finding (decision per P0/P1). Fix loops capped by `max_auto_fix_loops`; every loop ends
with the re-review above before the gate is asked again.
