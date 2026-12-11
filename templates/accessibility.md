# Accessibility while designing

The target is `review.accessibility` in `method.config.yaml` (default WCAG 2.2 AA). Each item is decided in the
stage that owns it, so S9 checks what was designed instead of finding it missing. Ids A-1 to A-12 are used in the
design check and in findings.

| Id | Item | S5 spec decides | S6 copy writes | S7 prototype builds and checks |
|---|---|---|---|---|
| A-1 | Contrast (1.4.3, 1.4.11) | – | – | Token pairs pass `tl-contrast`; no colour outside the tokens |
| A-2 | Name, role, value (4.1.2) | Which controls each state has and what they do | An accessible name for every control and icon button | Every control exposes its name and state |
| A-3 | Keyboard (2.1.1, 2.4.7) | Every action reachable without a pointer | – | Tab reaches every control; focus is always visible |
| A-4 | Focus order and focus on change (2.4.3) | Where focus goes after each transition, dialog and error | – | Focus moves as specified and never falls to the page |
| A-5 | Status messages (4.1.3) | Which changes are announced and how urgently | The announcement text | Live regions announce once, with current text |
| A-6 | Target size (2.5.8) | – | – | Targets at least 24 by 24 CSS px, or spaced |
| A-7 | Reflow and text size (1.4.10, 1.4.4) | – | Strings that survive 200 % text | No sideways scroll at 320 px wide with 200 % text |
| A-8 | Not by colour alone (1.4.1) | States that differ only in colour get a second cue | Text or icon label for each status | The second cue is visible |
| A-9 | Errors (3.3.1, 3.3.3) | Every error state has a recovery action | What happened and what to do next, in words | Errors are announced and focus goes to the fix |
| A-10 | Headings and landmarks (1.3.1, 2.4.6) | One title per screen | The screen titles | One h1 per screen, landmarks in place |
| A-11 | Motion and time (2.2.1, 2.3.3) | No time limit without a way to extend it | – | Animation respects reduced motion |
| A-12 | Plain language (3.1.5, advisory) | – | Short sentences, the user's words | – |

## Design check

S5, S6 and S7 each end with `<stage folder>/design-check.md`, written before the report:

1. The heuristic coverage table from `templates/heuristics.md`, one row per HE- heuristic, filled from this
   stage's work: **Findings** lists problems found and fixed in this stage (or `none`), **Looked at** names the
   ST- ids and how the design handles the heuristic there.
2. An accessibility table: one row per A- item this stage owns (see the table above), with how it is handled and
   the ST- or C- ids.
3. Anything not handled yet, written as `[NEEDS CLARIFICATION (team): ...]` or left for S9 with the reason.

Run `tl-heuristic-check <stage folder>/design-check.md`; it must report 10/10.
