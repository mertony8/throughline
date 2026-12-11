# Information architecture

Written at the start of S5, before the flows: the flows walk through the structure, so the structure comes first.
It answers which sections and screens the product has, how they are grouped, what they are called and how the user
moves between them. S3 directions already say where the feature lives; S5 makes it exact.

## What `05-spec/ia.md` holds
1. **Scope.** A new product: the whole structure. A feature in an existing product: where it attaches to the
   existing navigation (from `PROJECT.md`), what changes there, and its own structure below that point. Never
   redesign navigation the brief does not put in scope; write what you would change as a proposal.
2. **The tree.** Every node IA-n, indented under its parent, one line each starting with its id and type:
   `- IA-4 · screen · Trip alternatives`, where the type is section, screen or overlay (sheet, dialog). For each:
   label, what it holds (content and main actions), how the user gets there (entry points, including
   notifications and deep links), and the R- or I- ids it serves.
3. **Navigation model.** Global (tabs, drawer, top bar), local (within a section) and contextual (links between
   screens); the platform convention it follows (HE-4) and the depth of the deepest screen. Say why this model fits
   the content and the insights.
4. **Labels.** Each label in the users' words from the research (HE-2), with the I- id or quote id it rests on;
   the same thing has one name everywhere (HE-4). Labels that are guesses are marked
   `[NEEDS CLARIFICATION (users): ...]`.
5. **Content and growth.** Where lists can grow long, how the user finds an item (sort, filter, search) and what an
   empty section shows.
6. **How to test it.** A card sort or tree test plan for real users (tasks and the IA-n each should end on). A
   synthetic pre-test may try the tasks, but its result is a hypothesis, not a validation.

## Rules
- Every screen state in `states.yaml` names its screen: `screen: IA-n`. Every screen node in the tree has at least
  one state. `tl-trace-check --stage spec` checks both.
- The prototype's navigation follows the tree and its labels; S9 checks labels, grouping, depth and the way back
  (HE-2, HE-3, HE-4, HE-6).
- Also write `05-spec/ia.html`: the tree drawn as a sitemap (boxes and lines, top to bottom), self-contained, for
  the review page and the handoff.
