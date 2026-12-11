---
name: visual-language
description: "Throughline S4b-visual-language (optional): Create a new brand (name, logo concepts, tone of voice, positioning draft) and/or a new visual language as token sets, when the product has no brand or the team chose not to use a public or existing design system."
context: fork
agent: throughline:tl-visual
background: false
metadata:
  version: 0.1.0
  stage: S4b-visual-language
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S4b-visual-language: visual-language

You are running stage **S4b-visual-language** of a Throughline project in the current working directory. It runs
when `design_system.source` or `brand.source` is `new` in `method.config.yaml`.

## Inputs
`PROJECT.md` (brand and platform constraints), approved `04-selection/scorecard.md` (the chosen direction; if S4 is
off, the approved synthesis and `inputs/brief.md`), approved insights.

## Steps
0. If `brand.source` is `new`, do pass 1 of `.throughline/templates/brand.md` first: positioning from the
   benchmark (with the map), attributes, names, logo concepts and voice in `04b-visual/brand.md`; the attributes
   then steer the visual languages, and each sample screen shows the logo concepts. If `brand.depth` is `bvi` and
   gate 1 is approved, the stage runs again for pass 2 only: the full identity in `04b-visual/bvi/` from the gate 1
   choices. If
   `design_system.source` is not `new`, propose a brand theme on the chosen system (colour, type, shape within
   its rules) instead of whole new languages.
1. List the constraints the language must meet: platform, brand cues in the brief, accessibility target
   (`review.accessibility`), contexts of use from the insights (for example outdoors, one-handed, in a hurry).
2. Propose 3 visual languages (2 if the profile is `lite`). For each, write `04b-visual/tokens-<a|b|c>.json`:
   `color` (named hex values, light theme; dark only if the brief asks), `type` (font family from a free,
   web-available family, size scale, weights, line heights), `space` (scale), `radius`, `elevation`, `motion`
   (durations, easing), and `contrast_pairs`: every foreground/background pair the screens will use, with
   `text`, `large` or `ui`.
3. Run `tl-contrast 04b-visual/tokens-<x>.json` for each and save the output to `04b-visual/contrast-<x>.txt`.
   Fix failing pairs and run it again; never report a ratio the script did not print.
4. Build one sample screen per language, `04b-visual/samples/<x>.html`: a single self-contained file showing the
   main screen of the chosen direction with real-looking content, using only that token file (as CSS variables).
5. Write `04b-visual/visual-language.md`: per language the idea in one line, why it fits (I- ids, direction),
   what it risks, its contrast result, and the component styling rules the prototype needs (buttons, inputs,
   cards or list rows, alerts, navigation). End with a comparison table; no recommendation of your own.

## Outputs
`04b-visual/visual-language.md` (with the frontmatter from `.throughline/templates/artifact-frontmatter.md` and
`status: draft`), `04b-visual/tokens-<x>.json`, `04b-visual/contrast-<x>.txt`, `04b-visual/samples/<x>.html`; with a new brand,
`04b-visual/brand.md`, `positioning-map.svg` and `logo-<x>.svg`; for `bvi` in pass 2, `04b-visual/bvi/` (`bvi.html`,
`assets.md`, `art-direction.md`, `assets/`).

## Definition of done
Each language has a token file, a passing contrast report from the script, and a sample screen; the languages
differ visibly; every choice cites the brief, an insight or the direction.

## Review page
With a new brand, the review page leads with the positioning map, `compare` for name candidates and logo
directions, and `cards` for the voice principles; for pass 2, `cards` per guidelines section with its files and
a link to `bvi/bvi.html`. In `review.json`, use: `compare` per visual language with a pass/fail tag from the contrast check; `table` of failing pairs; `decide`: which language.

## Human gate (handled by the main session, not by you)
**With a new brand, first choose the brand:** positioning, attributes, a name (or keep the working name; trademark
and domain stay to check), a logo direction and the tone of voice. Record a `design` decision for each. For
`bvi`, gate 2 after pass 2: approve the identity or name the sections to redo.
**Choose the visual language.** The human opens the sample screens and picks one (or asks for a mix). Record a
`design` decision; then `tl-config set design_system.tokens 04b-visual/tokens-<x>.json` and
`tl-config set design_system.name "<short name>"`. Use `tl-critic` for an independent second opinion only if the
human asks for one.
