# Working in Figma

Used whenever `workbench.explore_in` or `workbench.design_tool` is `figma`. The main session works in Figma (stage
subagents have no connector tools). Build it right from the first frame; fixing structure at the end costs more
than doing it once.

## From the first frame
- **Components, not copies.** Use the design system's library components (public or team). If something is
  missing, make a local component with variants for its states (default, hover, focus, pressed, disabled, error,
  loading) instead of drawing it on the screen. Never detach an instance to change it; add a variant or property.
- **Auto layout everywhere.** Every frame, card, list and button uses auto layout with spacing from the tokens;
  no absolute positioning except overlays. Set resizing (hug, fill, fixed) so a screen survives longer text and
  200 % text size.
- **Variables and styles.** Colours, spacing, radii and type come from variables or styles bound to the token
  file (`design_system.tokens`); no raw hex values or one-off sizes.
- **Names that trace.** Screen frames are named after their state (`ST-12 Alternatives · empty`); text layers
  that hold copy are named after the copy key (`C-34`); components after the system's own names.
- **Pages.** Cover · Sitemap (the IA tree) · Flows · Screens (one section per IA section, states in order) ·
  Components · Handoff.
- **Prototype links** for the main path and every way back (HE-3), starting from the cover.
- **Accessibility in the file.** Focus order and accessible names noted on each screen (A-2 to A-4 in
  `templates/accessibility.md`); contrast pairs from `tl-contrast`.

## Brand library (new brand)
After the S4b gate, the main session builds a brand page in the file: colour and type variables from the chosen
tokens, the logo lockups and the icon set as components (from `04b-visual/bvi/assets/` when there is a full
identity), so the screens use them from the first frame.

## Handoff package (S10, when chosen)
- The file link and the prototype link, both opening without a login for the people who need them.
- The Handoff page: per screen, the ST- id, copy keys, interactions, focus order and edge cases (EC- ids), as
  Dev Mode annotations or notes next to the frame.
- Ready for Dev status on the finished sections; a short changelog on the cover.
- A check, written into `10-handoff/figma-handoff.md`: detached instances, raw colours, frames without auto
  layout, screens without an ST- name. Fix them, or list what is left.
