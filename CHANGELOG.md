# Changelog

All notable changes to Throughline. Versions follow SemVer. Skill changes also get a `skill-change` decision in
`decisions/method-decisions.jsonl`.

## [0.20.1] - 2026-12-12
### Changed
- README regrouped: why in three parts (control, evidence, design quality), a new "What you get" list of outputs,
  onboarding questions brought up to date, and no hard-coded version in the status line.
- Workflow diagram redrawn for the current stages: benchmark and new ideas in S3, brand in S4b, IA in S5, the
  output package in S10, the video script in S11, and the optional outputs in the Out box.
- New STATUS screenshots and a review page screenshot, both from a made-up demo project, light and dark.
- STATUS stage names follow the stages: "Benchmark & explore", "IA, flows, states, edge cases", "Handoff &
  package"; the S5 and S10 gates name the IA and the package.
- `docs/architecture.md` is no longer marked as a draft; S4b lists the brand and BVI outputs.

### Fixed
- Review page header: the extra gap before "· Review".

## [0.20.0] - 2026-12-11
### Added
- New brands are positioned against the S3 benchmark: a positioning map, the gap to own, and attributes that say
  how they differ from the benchmarked brands.
- `brand.depth`: `core` (positioning, names, logo concepts, voice, colour, type) or `bvi`, a full brand visual
  identity built in a second S4b pass after gate 1: logo system with lockups, clear space and misuse; colour and
  type usage; icon language with a starter set; art direction for photography and illustration with a reference
  board and prompt templates; graphic elements; layout; motion; voice in use; applications (app icon, splash,
  store, social, email). Output: `04b-visual/bvi/bvi.html` and an asset pack, offered as "Brand guidelines" in the
  output package. S7 uses the brand's logo and icons; Figma gets a brand library page.

## [0.19.0] - 2026-12-11
### Added
- Information architecture: S5 starts with `05-spec/ia.md` and `ia.html` (`templates/ia.md`): the tree of sections
  and screens (IA- ids), the navigation model, labels in the users' words and a card sort or tree test plan. S3
  directions sketch their structure, S4 scores it, every state names its screen (`screen: IA-n`) and
  `tl-trace-check` reports states without a screen and screens without a state. S7 builds the navigation from it,
  S9 reviews it, S10, the deck and Figma include it.
- Brand add-on (`templates/brand.md`): onboarding asks whether there is a brand (`brand.source`: existing, host,
  new, decide-later). A new brand runs S4b first for a positioning draft, attributes, name candidates (trademark
  and domain marked unchecked), logo concepts and a tone of voice; S6 writes copy in that voice.
### Changed
- `tl-config` switches S4b on when either `design_system.source` or `brand.source` is `new`, and adds a missing
  section to an older config.

## [0.18.0] - 2026-12-11
### Added
- Output package asked before S10 (late on purpose, since needs change on the way): engineering notes plus any of
  a presentation (sections, audience, format and length chosen by the user; `templates/deck.md`), a service
  blueprint in the classic lanes with fail, wait and pain points (`templates/service-blueprint.md`) and a Figma
  handoff package. Saved in `inputs/package.md` and `handoff.package`; S10 builds each from approved artifacts,
  the main session exports them.
- `templates/figma.md`: Figma work uses library components with variants, auto layout, variables bound to the
  tokens and frames named by ST- id from the first frame, and a Handoff page with annotations at the end.

## [0.17.0] - 2026-12-11
### Added
- Before S11 the main session asks whether to prepare a walkthrough video. If yes: length (from the deliverables,
  else the user's own answer, never suggested), language, audience, a style sample and what to leave out
  (`inputs/video.md`). S11 then writes `11-retro/video-script.md`: tabs to open, timed sections with what is on
  screen and what to say, words fitted to the length, lines in the user's voice, `[YOUR WORDS: ...]` where only
  they can say it, and a source for every figure. The script is written with Sonnet 5.5.

## [0.16.0] - 2026-12-11
### Changed
- Review pages use the same visual language as STATUS.html: the same header with the stage icon and a link back,
  the light/dark switch, cards with the same radius and shadow, glance tiles with an icon, the same tags and footer.
  Review-only classes no longer override the STATUS components of the same name (tiles, chips, flow steps).

## [0.15.0] - 2026-12-11
### Added
- Accessibility target `latest-aa` (the new default): Level AA of the latest WCAG that is a W3C Recommendation,
  today WCAG 2.2 (WCAG 3.0 is a Working Draft). A version named in the brief is the floor. S0 asks to confirm it
  when the plugin's check date is over six months old.
- `review.accessibility_laws`: ADA Title II and III, Section 508 and the European Accessibility Act, each mapped to
  the WCAG level it requires (`templates/accessibility.md`). S0 proposes them from the brief, S9 adds a compliance
  table, and the handoff says what is left to the client's legal review.

## [0.14.0] - 2026-12-11
### Added
- S3 starts with a benchmark (`03-concepts/benchmark.md`): at least three comparable products, one from another
  domain, with sources (`workbench.benchmark`: web with generic public terms only, knowledge, or off), and an
  inspiration list tied to insights. It also proposes new ideas nobody asked for (`new-ideas.md`, N- ids); the S4
  gate decides take, later or no for each.
- `templates/accessibility.md`: twelve accessibility items (A-1 to A-12) mapped to the stage that owns each.
- Design check: S5, S6 and S7 each end with `design-check.md` (all ten heuristics plus their accessibility items)
  checked by `tl-heuristic-check`; S7 runs axe on every route before its report.
- Open questions carry who can answer them: `[NEEDS CLARIFICATION (users|stakeholders|team): ...]`. STATUS.html
  tags and counts them; the handoff groups them. An open question never blocks the next stage.
### Changed
- S9 findings name the stage they escaped from; the review page and the retro count them.
- The S6 copywriter can run its own checks (shell access).

## [0.13.0] - 2026-12-11
### Added
- Snapshots: `tl-status --as-of <time> --label <name>` writes `STATUS-<name>.html` from the logs up to that time
  (active time, runs, cost, decisions), labelled as a snapshot and without auto-refresh, so the status as submitted
  stays available after later rework. `tl-time --as-of <time>` prints the same figures.
- Optional `project.milestone` and `project.milestone_label`: STATUS.html's time tile also shows active time up to the
  milestone.
### Fixed
- `tl-code-check` skips generated `review.html` and `STATUS.html` pages, which it counted as duplicated code.

## [0.12.0] - 2026-12-10
### Added
- `templates/heuristics.md`: Nielsen's ten usability heuristics as HE-1 to HE-10, with what to look at in a
  prototype for each, and the coverage table S9 writes.
- `tl-heuristic-check <findings.md>`: coverage n/10, findings per heuristic; fails when a row is missing,
  unchecked, has neither findings nor the ST- ids looked at, or when a finding cites a heuristic its row omits.
### Changed
- S9 reviews against all ten heuristics, cites HE- ids in each finding, writes the coverage table, runs
  `tl-heuristic-check` (definition of done: 10/10) and shows coverage on its review page; re-reviews update it.
- S5 edge cases say how each error is prevented or recovered from, and every state has a way back (HE-3, HE-5,
  HE-9). S6 error messages say what happened and what to do next, and unfamiliar terms are explained where they
  appear (HE-2, HE-9, HE-10).

## [0.11.0] - 2026-12-10
### Added
- Optional `project.description`: one or two sentences shown under the STATUS.html heading in smaller text, so the
  title can stay short. Onboarding proposes a short title and a description from the user's answer.
- `templates/code-style.md`: one code style for every stage that writes code. Nothing written twice (parametric
  functions and components, data-driven states), values from tokens, copy deck and constants, comments only where
  the code cannot say why.
- `tl-code-check <folder>`: files, non-blank lines, comment share (flagged above 10%) and duplicated blocks of six
  or more matching lines; skips dependencies, builds and generated files.
### Changed
- Every stage agent follows the code style; S1 and S7 run `tl-code-check` before reporting, S7's definition of done
  includes it, and S9 reports code quality findings from it.

## [0.10.1] - 2026-12-09
### Changed
- README rewritten for the current version: workflow diagram (`docs/images/throughline-flow.svg`, light and dark),
  STATUS.html screenshots from a made-up demo project, what gets measured, how to update, and how to give feedback.
- Plugin and marketplace manifests name the author and homepage; plugin icon added.
- STATUS.html journey fits twelve stages at laptop width: dots show the stage id, and the state only for the stage
  waiting for you or next; the open-questions tile hides "+0".

## [0.10.0] - 2026-12-09
### Added
- **STATUS.html redesign.** A journey strip of stage dots grouped by phase (Understand, Shape, Build and check, Hand
  off), each with its own icon, a check or attention badge and its state; the current stage pulses and every dot
  links to its row. The project's platform (new `project.platform`: mobile app, web app, website, desktop, tablet,
  wearable, responsive, other) shows as icon chips next to the design system, stack and profile. Tiles show active
  time, agent runs with estimated cost, decisions (and how many differ from the AI's proposal), AI errors caught
  and open questions. A light/dark switch sits top right and remembers the choice. The plugin version is in the
  footer. Onboarding asks the platform.
- Each stage row warns "No agent run logged" when a finished stage has no subagent run: the stage ran in the main
  session (wrong model, no time or token record).
- `tl-log-run --backfill` also recovers main-session activity (the minute of each message and of each working
  minute, timestamps only) from the session transcripts.
- `tl-log-decision --ai-recommended`, and a refusal of `--ai-overridden` on a human-proposed option.
### Fixed
- Stages ran in the main session when the session loaded an outdated plugin version, so S6 v1, S7 on day two, the
  S8 personas, S9 and S10 had no subagent, no routed model and no logs in the pilot project. The orchestrator
  now checks after every stage and at every gate (after a backfill) and asks for an update and a new session.
- `tl-time`: a long agent run with nothing else logged is active time, not a break; AI time is wall-clock time
  while any agent ran (parallel runs are shown separately as agent time). The calculation moved to `_tl_time.py`.
- Run log: lines from hooks before 0.9 (launch records, last-request tokens) are dropped once transcript-based lines
  exist, so run counts and costs are not doubled.
- A stage without a gate (S3) shows as done once a later stage has started. Open questions count only stages
  that are not finished; questions left in finished stages are counted apart.
- `tl-trace-check` compares the requirement ids of each state in `trace.json` with `states.yaml` (it only checked
  that the state was present). The prototype skill defines the `trace.json` shape.
### Changed
- S9 review: a fix round ends with a re-review of the new version that closes, keeps or reopens each finding.

## [0.9.0] - 2026-12-07
### Fixed
- **Run logging never fired for stages.** Stages run as forked skills (the Skill tool), and the hook listened to
  the Agent tool only, so `logs/runs.jsonl` stayed empty. The hook now also matches Skill and reads each Throughline
  subagent's own transcript: start, end, active duration and all tokens per model (input, output, cache read,
  cache write), not just the last request. Only timestamps, models and counts are read. `tl-log-run --backfill`
  recovers runs from earlier sessions of a project.
### Added
- **Active time instead of calendar time.** `UserPromptSubmit` and `Stop` hooks log a timestamp and the current
  stage (never the message) to `logs/activity.jsonl`. `tl-time` puts runs, activity and decisions on one timeline,
  leaves out gaps over 30 minutes as breaks (a night between two sittings does not count) and reports per stage the
  active time, split into AI runs and human and main session; it writes `logs/TIME.md` and lists what the logs
  cannot see.
- `tl-clock in` / `tl-clock out`: optional manual marks that also count reading time; `tl-time` shows both figures.
### Changed
- S11 retro uses active time from `tl-time`, never the span from first to last timestamp, and says the baseline is
  an estimate while the active time is measured. `RUNS.md` shows full token counts and an estimated cost per run.

## [0.8.1] - 2026-12-07
### Changed
- STATUS.html is the one screen for the whole run: each stage row shows the review headline, the decisions taken
  there (title and what was chosen), the number of AI errors caught, an "Open the review" button and the output
  files folded. The gate text shows only while the stage is not done.

## [0.8.0] - 2026-12-07
### Added
- **Visual review page per stage.** Stage agents write `review.json` (schema in `templates/review.schema.md`)
  instead of `review.md`. `tl-gate-review` renders it into `<stage>/review.html`: a headline, decision cards with
  the recommended option, up to four glance tiles, colour-coded watch-outs and what changed; then folded detail
  built from visual blocks (cards grouped by tag, bars, side-by-side compare, flow, tables, callouts, the S2
  requirement matrix) and every document of the stage rendered for reading, so nobody has to read raw Markdown.
- Glance tiles are checked against the cited file; a figure not found there is marked.
- Each stage skill says which blocks suit its review.
- STATUS.html links every stage's review page; STATUS stays the progress tracker.
### Changed
- The review page is built after every stage run, not only at the gate; the chat shows the short brief the script
  prints and the page link.
- Gates iterate: input instead of a decision leads to a new version with `changes` filled and a rebuilt page.

## [0.7.1] - 2026-12-07
### Changed
- The gate review is a short brief, not a summary of everything: about 150 words in three parts, **Decide** (1–3
  decisions with a recommendation and the reason that matters most), **What changes the decision** (at most 3
  findings with sources) and **Watch out** (at most 2 risks). The chat shows only this brief and offers to go
  deeper.
- `review.html` puts the brief on top and folds the detail (S2 matrix, open questions, decisions, files) below.
  The user found the 0.7.0 review too detailed to support a decision at a glance.

## [0.7.0] - 2026-12-07
### Added
- **Gate review.** Every stage agent ends by writing `review.md` for the human: in short, key points with sources,
  numbers that matter, flags and limits, what the gate decides (options, evidence, recommendation) and where to look
  first. In the conversation language; nothing the artifacts do not say.
- `tl-gate-review <stage>` renders `<stage>/review.html`, a local page with the review, percentage bars, the stage's
  files, open questions and decisions, and for S2 a requirement to insight matrix (supports, challenges with notes,
  insight strength, requirements without evidence highlighted). STATUS.html links it while the gate waits.
### Changed
- The gate step presents the review in the chat, so the user can decide without opening files, instead of a short
  summary with links. Found in the first real run: the S2 gate amounted to "details are in requirements.yaml,
  approve?".

## [0.6.2] - 2026-12-07
### Fixed
- S1 data prep lists the identifier columns and what they can establish before comparing rows. One row is one
  response: no claim that two rows are the same person or a repeat submission unless an identifier shows it.
  Identical answers are reported as a pattern with the check behind it and the chance of a match.
- Data-quality checks flag rows instead of removing them; the script excludes only rows the human lists in
  `EXCLUDE` at the gate, and prints affected figures with and without the flagged rows.
- S2 puts S1 flags under "Data limitations", worded as what the data shows. Found in the first real run: S1
  called matching responses duplicates without any respondent identifier, and S2 proposed carrying that forward.

## [0.6.1] - 2026-12-07
### Fixed
- Onboarding step 6b no longer shows example numbers for the manual baseline; a general rule forbids suggesting
  figures the user is asked to estimate. Found in the first real run: the model invented a sample answer with
  hours, which anchors the estimate it is meant to keep unbiased.

## [0.6.0] - 2026-12-07
### Added
- Onboarding step 3b **Deliverables and constraints**: reads formats, page limits, required links, a video, tool
  and design-system rules from the brief or the pasted task; the user confirms; saved to `inputs/deliverables.md`.
- Onboarding step 6b **Manual baseline**, asked before any AI output exists, saved to `inputs/baseline.md`
  (template `templates/baseline.md`); S11 compares against it.
- `handoff` config: `format`, `page_budget`, `links_first`, `ai_statement`.
- S10 notes open with the required links (`[LINK NEEDED: ...]` when unknown) and can end with an "AI use and data
  handling" section built from the logs. `tl-approve` refuses a file with an unfilled link.
- S11 writes `11-retro/walkthrough-outline.md`: a 5-minute outline for a video or review call, every item pointing
  to a real file or log entry.
- Publishing step: preview link checked in a private window and recorded as `preview_url`.
### Changed
- Design system options respect limits stated in the brief or the deliverables.
- Export of the engineering notes happens in the main session after the S10 gate, in `handoff.format`.

## [0.5.0] - 2026-12-07
### Added
- **Design system source**: `design_system.source` is `public`, `team`, `new` or `decide-later`, with `location`
  and `tokens`. Onboarding explains the process and cost of each option before asking.
- **Team design system**: from a Figma library (turned into `inputs/design-system/tokens.json` by the main session
  before S7), a code package, or token files; treated as confidential input.
- **S4b Visual language** (optional, `skills/visual-language`, agent `tl-visual` on Fable 5.2): 2–3 visual
  languages as token files with a sample screen each, and a gate to choose one. Runs only when the source is `new`.
- `tl-contrast`: WCAG contrast ratios for a token file or a colour pair; exits 1 on failure.
- `tl-config` adds a key missing from an existing section (older configs) and keeps S4b in step with the source.
### Changed
- The S7 pre-flight table includes the design system row; the stack proposal depends on the source.
- The prototype uses only the chosen tokens for `team` and `new`.
- STATUS.html shows the design system source and S4b; the S7 pre-flight card also appears while the design system
  is undecided.

## [0.4.0] - 2026-12-07
### Added
- **Workbench** section in the config: `explore_in`, `design_tool`, `stack`, `hosting` (all `decide-later` by default).
- Onboarding step 7 "Design system and workbench": detects connected design tools (Figma, Claude Design), offers
  only what is available plus "code in this session only" and "decide later", explains how to connect one.
- **Pre-flight gates.** Before S3: the exploration medium. Before S7: a toolchain proposal (stack, structure, where
  design lives, preview host) that the user accepts, changes or replaces; logged as a process decision.
- After S7, when a design tool is connected, the main session pushes key screens to it and records the file in
  `07-prototype/trace.json`.
- STATUS.html shows a pre-flight card when the next stage needs a tool decision, and the design system and design
  tool in the header.
### Changed
- `explore` follows `workbench.explore_in` (written concepts, single-file code sketches, or a frame brief).
- `prototype` stops if the stack or host is still undecided, and prepares deploy without running it.

## [0.3.0] - 2026-12-06
### Added
- **STATUS.html**: a self-contained project status page in the workspace (stage timeline, what is waiting for
  the user, open questions, recent decisions, agent runs). Rewritten automatically after every stage run,
  approval, decision and config change; auto-reloads every 20 s. In the conversation language (en, tr).
- Onboarding step 0: asks the language when the user typed only the command.
- Onboarding orientation: explains phases, gates, outputs and the status page before any setup question;
  recap with the stage plan before S0; one-line "where we are" after every stage and gate.
- `tl-config set profile <lite|standard|full>` switches the stage toggles deterministically.
- `project.title` in the config.
### Changed
- `tl-status` shows stage states and the pending gate, in the conversation language.
### Fixed
- `tl-config` validates the profile before writing and quotes values containing ':'.

## [0.2.1] - 2026-12-06
### Fixed
- Stage skills now fork into `throughline:tl-*` agents: plugin agents are namespaced by Claude Code, so the
  unprefixed names in 0.2.0 would not resolve. Orchestrator invokes stage skills with the `throughline:` prefix.
- Docs: the orchestrator command is `/throughline:throughline`.

## [0.2.0] - 2026-12-06
### Added
- Guided onboarding: `/throughline` (or `/throughline start`) asks what you are designing, takes or drafts a brief,
  collects research, sets confidentiality, depth, output language and design system, then sets the project up.
- `/throughline help`.
- `tl-config` (read/set one config value) and `tl-scan-names` (redaction candidates for a human to confirm).
- Language settings: conversation follows the user; artifacts use `language.artifacts`.
- Portable commands: `tl-init` copies them into `.throughline/bin`, so stages also work outside Claude Code.
- MIT licence. Synthetic test fixture `evals/fixtures/mini-library`. Smoke-test guide `docs/testing.md`.
- Method decisions D-008 (licence) and D-009 (Claude Code first, separate repo).

## [0.1.0] - 2026-12-06
### Added
- Architecture draft, benchmark and synthetic-user research (`docs/`).
- 14 stage subagents with explicit model and effort (`agents/`).
- 13 stage skills (skeletons, forked into their stage agents) and the `throughline` orchestrator skill.
- Templates: artifact frontmatter, PROJECT.md, decision schema, persona card, edge lenses.
- Commands: tl-init, tl-redact, tl-log-decision, tl-approve, tl-status, tl-trace-check, tl-render-logs,
  tl-check-public, tl-log-run (PostToolUse hook).
- Method decision log D-001…D-007.
