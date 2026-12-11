# Accessibility while designing

## Which standard

**Target.** `review.accessibility` in `method.config.yaml`. The default `latest-aa` means Level AA of the latest
WCAG that is a W3C Recommendation: **WCAG 2.2** (checked 2026-12-11; WCAG 3.0 is still a Working Draft and is not a
target). When the brief names a version, that version is the floor: use it, or the latest if that is newer, and say
which in `PROJECT.md`. If the check date above is more than six months old, S0 adds
`[NEEDS CLARIFICATION (team): confirm WCAG 2.2 is still the latest W3C Recommendation]`.

**Laws.** `review.accessibility_laws` lists the laws that apply where the product will be used, set at S0 from the
brief (who runs the product, which country). Each maps to a WCAG level; the project target must cover every one.

| Id | Law | Who it covers | Technical standard | Covered by WCAG 2.2 AA? |
|---|---|---|---|---|
| ada-title-ii | Americans with Disabilities Act, Title II (US) | State and local government, including public transit agencies | WCAG 2.1 AA (DOJ rule of 2024; compliance dates moved in April 2026 to 26 April 2027 for entities serving 50,000 people or more and 26 April 2028 for the rest) | Yes, apart from 4.1.1 Parsing, which 2.2 dropped as obsolete |
| ada-title-iii | ADA, Title III (US) | Businesses open to the public | No standard written into the rule; WCAG 2.1 AA is the usual reference in DOJ guidance and settlements | Yes, as above |
| section-508 | Section 508 (US) | Federal agencies and what they buy | WCAG 2.0 AA | Yes |
| eaa | European Accessibility Act (EU) | Many consumer products and services, including passenger transport | EN 301 549, which builds on WCAG | Check the EN 301 549 version in force |
| none | None named | – | – | – |

Laws can require more than a website or app: accessible formats, alternative channels, staff procedures. Those are
outside the prototype; S0 lists them as `[NEEDS CLARIFICATION (stakeholders): ...]`. Throughline checks design
against the standard; legal compliance is for the client's legal team to confirm.

## Items

Each item is decided in the stage that owns it, so S9 checks what was designed instead of finding it missing. Ids
A-1 to A-12 are used in the design check and in findings.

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
