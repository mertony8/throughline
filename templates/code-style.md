# Code style for every Throughline stage that writes code

Applies to the S7 prototype, the S1 analysis script, S4b sample screens, S8 test scripts and any code a later
fix round changes. The aim: code an engineer would accept in review, short enough to read, with nothing written
twice.

## Write it once (DRY)

- When the same logic, markup or style appears a second time, extract it into one function or component with
  parameters, and call it from both places. A third copy is never acceptable.
- Screens and states are data-driven: describe them as data (states, copy keys, items) and render them with
  shared components, instead of copying a screen and editing it.
- Shared helpers live in one module per concern (for example `format.ts`, `data.ts`, `ui/`), imported where they
  are needed. No copy of a helper inside another file.
- Values come from one place: design tokens for colour, type, spacing and radius; the copy deck for strings
  (by C- key); constants for limits and thresholds. No magic numbers or hard-coded strings in components.

## Small, parametric, predictable

- One function or component does one thing; its name says what. Prefer short functions to long ones.
- Pass what a function needs as parameters; return results instead of changing shared variables. Shared
  functions are fine; shared mutable state is not, except for the app's one state store when the stack has one.
- Use classes only for something that holds state and behaviour together; otherwise plain functions and
  components.
- Follow the stack's standard conventions and formatter (TypeScript/React: ESLint and Prettier defaults;
  Python: PEP 8). Types on public functions where the language has them.

## Comments: as few as possible

- Clear names and small functions replace comments. Do not write comments that repeat what the code says, section
  banners, change notes ("fixed", "updated", "new"), or commented-out code.
- Write a comment only for what the code cannot say: why a non-obvious choice was made, a constraint from outside
  (a browser bug, a library limit), or the source of a number or rule (an R-, D- or F- id).
- No TODO without the open question or finding id it waits for.

## Check before you report

Run `tl-code-check <folder>` on the code you wrote (for S1, on `01-data`). Remove every duplicated block it
reports, or say in your report why it must stay. Keep the comment share low; the check flags it above 10%.
Put the result (files, lines, comment share, duplicated blocks) in your report and in a `glance` tile of
`review.json`, with the command as its source.
