# Brand (add-on)

Runs inside S4b when `brand.source` is `new`: a new product with no brand yet. It comes before the visual language
because the voice shapes the copy (S6) and the brand attributes shape the tokens. The output is a working brand to
design and test with, not a finished identity: say so on every page.

## What S4b writes in `04b-visual/brand.md`
1. **Positioning draft.** For [segment] who [need, from I- ids], [product] is a [category] that [main benefit];
   unlike [the alternative they use today], it [difference]. Marked draft; if a strategy document exists in
   `inputs/`, take it from there instead.
2. **Brand attributes.** Three to five, each with what it means and what it does not mean, each tied to an insight.
3. **Name.** Up to five candidates (plus the working name from the brief): the idea behind each, how it sounds in
   the product's languages, and what it could be confused with. Write for every candidate:
   `[NEEDS CLARIFICATION (stakeholders): trademark and domain not checked]`. Never claim a name is available.
4. **Logo concepts.** Two or three simple marks as SVG (`04b-visual/logo-<x>.svg`), each with a wordmark set in the
   chosen type, working at app-icon size and in one colour. Concepts to choose a direction, not final artwork; a
   designer finishes the chosen one.
5. **Tone of voice.** Three or four principles, each as "we are … / we are not …", with the words to use and to
   avoid (from the research vocabulary), and three real situations from the brief rewritten in the voice: a normal
   message, an error, an empty state. S6 writes all copy in this voice.

## Existing brand
When `brand.source` is `existing`, the guidelines live in `brand.guidelines` (copied into `inputs/brand/`, treated
as confidential). S4b and S6 follow them; nothing in them is redesigned. `host` means the product lives inside
another brand (for example a feature in an existing app): follow the host's voice and look.
