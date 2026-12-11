# Brand (add-on)

Runs inside S4b when `brand.source` is `new`: a new product with no brand yet. It comes before the copy (S6) and the
prototype (S7) because the voice shapes the words and the identity shapes the screens. What it makes is a working
identity to design, test and present with. A designer finishes the logo and the key artwork, and a lawyer checks
the name: every page says so.

`brand.depth` sets how far it goes:
- **core**: positioning, attributes, name candidates, logo concepts, tone of voice, colour and type. Enough to
  design the product in its own voice and look.
- **bvi**: core plus a full brand visual identity: logo system, colour and type usage, icon language with a
  starter set, art direction for imagery and illustration, graphic elements, layout, motion, applications, the
  guidelines document and an asset pack.

S4b runs in two passes, each ending at a gate: **pass 1** makes the choices (positioning, name, logo direction,
voice, visual language); **pass 2** (`bvi` only) builds the full identity from those choices.

## Pass 1: choices (`04b-visual/brand.md`)
1. **Positioning from the benchmark.** Read approved `03-concepts/benchmark.md`. Pick the two dimensions that
   matter most to the users (from I- ids) and place each benchmarked product on them: a positioning map
   (`04b-visual/positioning-map.svg`) with sources. Name the gap the product can own and write the statement:
   for [segment] who [need], [product] is a [category] that [main benefit]; unlike [the alternative], it
   [difference]. Draft, unless a strategy document is in `inputs/`; then take it from there. If S3 did not run,
   benchmark three to five brands in the category first, the same way S3 does, and say so.
2. **Brand attributes.** Three to five, each with what it means and what it does not, tied to an insight and to the
   gap on the map. Say how each differs from the benchmarked brands.
3. **Personality** in one line, as a shortcut for writers and designers; never instead of the attributes.
4. **Name.** Up to five candidates plus the working name from the brief: the idea, how it sounds in the product's
   languages, what it could be confused with (including the benchmarked names). Write for each
   `[NEEDS CLARIFICATION (stakeholders): trademark and domain not checked]`. Never claim a name is available.
5. **Logo concepts.** Two or three directions as SVG (`04b-visual/logo-<x>.svg`): mark and wordmark, each working
   at app-icon size and in one colour, each explained by the attributes. Directions to choose from, not final
   artwork.
6. **Tone of voice.** Three or four principles as "we are … / we are not …", words to use and to avoid (from the
   research vocabulary), and three real situations rewritten in the voice: a normal message, an error, an empty
   state.
7. **Visual languages** (the rest of S4b) take the attributes as their brief: each language shows the logo
   concepts in its colours and type on its sample screen.

Gate 1: positioning, attributes, name (or keep the working name), logo direction, voice, visual language.

## Pass 2: brand visual identity (`bvi` only, `04b-visual/bvi/`)
Built only from the gate 1 choices. Each section of the guidelines has a rule, the reason (attribute or insight),
a correct example and a misuse example.

| Section | What it holds | Files |
|---|---|---|
| Brand foundations | Positioning, attributes, personality, voice (from pass 1) | – |
| Logo system | The chosen direction worked out: primary, horizontal and stacked lockups, the mark alone, one-colour and reversed versions, clear space, minimum sizes (print and screen), placement, misuse | `assets/logo/*.svg` |
| Colour | Palette with roles (brand, accent, neutral, semantic), proportions, which pairs may carry text (from `tl-contrast`), light and dark, misuse | `assets/tokens/tokens.json`, `tokens.css` |
| Typography | Families (free and web-available), hierarchy from display to caption, pairing, line length, numerals, what to avoid | type specimen in the document |
| Iconography | The icon language: grid, keyline shapes, stroke, corners, fill, metaphors; a starter set of the icons the product needs (from the IA and states), drawn on the grid | `assets/icons/*.svg` |
| Art direction | Photography: subjects, composition, light, colour treatment, people and diversity, what to avoid. Illustration: style, line, colour, level of detail. A mood board of public references (links and sources, never copied images) and prompt templates for image tools, with what to check in their output | `art-direction.md` |
| Graphic elements | Shapes, patterns or supergraphics drawn from the mark, and how to use them | `assets/graphics/*.svg` |
| Layout | Grid, margins, spacing scale, how logo, type and imagery sit together | – |
| Motion | Principles, durations and easing (from the tokens), what moves and what never does; reduced motion | – |
| Voice in use | The tone of voice applied to UI, notifications, store listing, social | – |
| Applications | App icon (all sizes), splash or launch screen, store screenshots template, a social post, an email header, any physical touchpoint the brief names | `assets/applications/*.svg` or `.html` |

Write the guidelines as `04b-visual/bvi/bvi.html` (self-contained, a page per section, ready to export to PDF)
and list every asset with its use in `04b-visual/bvi/assets.md`. Run `tl-contrast` on the final tokens. Pass 2
adds nothing outside the gate 1 choices; anything new goes to the gate as a proposal.

Gate 2: approve the identity, or name the sections to redo.

## Limits to state
- No images are generated in the stage; art direction describes and references, and prompt templates are for the
  team's own image tools, used under their licence.
- Never copy or trace a benchmarked brand's logo, icons or imagery; references are links with sources.
- The logo, icons and graphics are clean SVG, but a designer reviews and finishes them; the name and the logo need
  a trademark search before use.

## Existing brand
When `brand.source` is `existing`, the guidelines live in `brand.guidelines` (copied into `inputs/brand/`, treated
as confidential). S4b and S6 follow them; nothing in them is redesigned. `host` means the product lives inside
another brand (for example a feature in an existing app): follow the host's voice and look.
