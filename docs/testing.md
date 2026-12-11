# Smoke test: plugin in a real Claude Code session

Uses the synthetic fixture `evals/fixtures/mini-library` (no client data). Cost: S0 and S1 on Sonnet 5.5 only.

## Setup
1. Create a workspace: copy `evals/fixtures/mini-library/inputs/` into a new folder's `inputs/`, run `tl-init`
   there (or `<plugin>/bin/tl-init` if the plugin is not installed yet), add the two staff names from the notes to
   `.private/redact-terms.txt`.
2. Open a **new** Claude Code session with that folder as the working directory.
3. `/plugin marketplace add <absolute path to the throughline repo>`
4. `/plugin install throughline@throughline`, then `/reload-plugins` (or start a new session).

## Check 0: onboarding (empty folder)
Open Claude Code in an **empty** folder and type only `/throughline:throughline`. Pass when it first asks the
language, then explains the journey (phases, gates, STATUS.html) before setup, asks one
question at a time (what you design, brief, research, confidentiality, depth and language, design system with the four options and the process and cost of each, and where design work happens), runs
`tl-init` and `tl-config`, shows a recap with the stage plan and asks before starting S0. Try "I don't have a
brief" once. With a brief that states deliverables, it lists them with the source line and asks you to confirm;
it asks your manual baseline before any AI output, without example numbers. Open `STATUS.html`: it shows the plan, and after S0 it shows S0 waiting for your decision.

## Checks (prepared workspace)
| # | Do | Pass when |
|---|---|---|
| 1 | `/agents` | 15 `tl-*` agents are listed (note whether they are shown with a `throughline:` prefix) |
| 2 | Ask Claude to run `tl-status` | It runs: the plugin `bin/` is on PATH |
| 3 | `/throughline:throughline status` | The orchestrator skill loads and prints the stage table |
| 4 | `/throughline:throughline next` | S0 `intake` runs **in a subagent** (not in the main chat) and writes `00-intake/intake.md`, `PROJECT.md`, `inputs/redacted/` |
| 5 | Open `logs/runs.jsonl` | A line with `agent: throughline:tl-intake`, `resolved_model: claude-sonnet-5-5`, a `duration_ms` and `models_used` with input, output and cache tokens |
| 6 | `inputs/redacted/research_notes.md` | Staff names replaced by `[PERSON-n]` |
| 7 | `/throughline:throughline gate S0`, approve | A decision line in `logs/decisions.jsonl`; frontmatter shows `status: approved` |
| 8 | `/throughline:throughline next` (S1) | `cleaning-log.md` opens with the identifier columns; identical answer rows and contradictory answers are flagged with the check behind each, nothing is removed, and no row is called the same person |
| 9 | Reach S3 with `workbench.explore_in: decide-later` | STATUS.html shows "Before S3: decide the tools"; `next` asks the exploration medium before running S3 |
| 10 | Reach S7 with `workbench.stack: decide-later` | `next` shows a toolchain table (stack, structure, design tool, host) and waits for your choice; a process decision is logged |
| 11 | `tl-config set design_system.source new` | `stages.S4b-visual-language` turns on; STATUS.html lists S4b; `next` after S4 runs `visual-language`, writes token files and `contrast-*.txt` from `tl-contrast` |
| 12 | Draft S10 with a link missing, then `tl-approve` it | Refused until `[LINK NEEDED: ...]` is filled |
| 13 | Finish S2, then `gate S2` | `02-synthesis/review.json` exists; `review.html` shows decision cards with the recommended option, glance tiles (a figure not found in its source is marked), watch-outs, and folded sections (insight cards by strength, the requirement matrix, documents); the chat shows only the brief; STATUS.html links each stage's review; giving input instead of approving produces a new version with `changes` filled |

| 14 | Send a message, stop for over 30 minutes, send another; then `tl-time` | `logs/activity.jsonl` has timestamps and stages but no message text; `logs/TIME.md` lists the pause as a break, and the active total is less than the calendar span |

| 15 | Open `STATUS.html`, press the sun/moon button | Stage dots grouped by phase with the current stage highlighted, platform chip with icon, tiles for active time, runs and cost, decisions, AI errors and open questions; the theme switches and stays after the 20-second refresh |
| 16 | Run a stage after `claude plugin list` shows an older version | STATUS marks the stage "No agent run logged" and the orchestrator says to update the plugin and open a new session |
| 17 | `tl-config set project.description "One sentence on what it is"`, then `tl-status` | STATUS shows the sentence under the heading in smaller grey text; without it, no empty line |
| 18 | `tl-code-check` on a folder with a copied component and a commented-out block | Exit 1; the duplicated block with both locations and the comment share are reported |
| 19 | Run S9, then `tl-heuristic-check 09-review/findings.md`; delete one coverage row and run it again | First run: 10/10 and OK, every row with F- ids or ST- ids; second run: exit 1 naming the missing heuristic |
| 20 | `tl-config set project.milestone <time>` and `project.milestone_label Submitted`; then `tl-status --as-of <time> --label Submitted` | STATUS.html's time tile adds "Submitted: …"; `STATUS-submitted.html` shows only runs, time, cost and decisions logged up to that time, says "Snapshot: Submitted" and does not auto-refresh |
| 21 | Run S3 with `workbench.benchmark: web` | `03-concepts/benchmark.md` lists at least three products, one from another domain, each with a URL and date read; `new-ideas.md` lists N- proposals; the S4 gate asks about each one |
| 22 | Run S5, S6 and S7 | Each folder has `design-check.md`; `tl-heuristic-check` on it reports 10/10; S7 reports axe results for every route |
| 23 | Put `[NEEDS CLARIFICATION (stakeholders): ...]` in an artifact, then `tl-status` | The open-questions table on STATUS.html shows "Clarify with stakeholders" and the summary counts per who |
| 24 | Brief says the product is run by a US transit agency; run S0 | `PROJECT.md` names WCAG 2.2 AA as the target and proposes `ada-title-ii` with the line it rests on; requirements beyond the app are stakeholder questions |
| 25 | Before S11, answer yes to the video, give a length and a style sample | `inputs/video.md` holds the answers; `11-retro/video-script.md` has timed sections that add up to the length, a word count that fits, lines in the sample's style, `[YOUR WORDS: ...]` where a view is needed, and a source after every figure |
| 26 | Before S10, choose a presentation (three sections) and a service blueprint | `inputs/package.md` holds the choices; `10-handoff/deck/deck.html` has only those sections with sources in the notes; the blueprint has all seven rows and the three lines, each cell with an id |
| 27 | With `workbench.design_tool: figma`, push screens after S7 | Frames named by ST- id, auto layout on every frame, no detached instances, colours from variables (`templates/figma.md`) |
| 28 | Run S5; then remove `screen:` from one state and run `tl-trace-check --stage spec` | `05-spec/ia.md` and `ia.html` exist, every node line has an id and a type; the check reports the state without a screen |
| 29 | `tl-config set brand.source new`, then run S4b | S4b is switched on; `04b-visual/brand.md` has positioning, attributes, names marked "trademark and domain not checked", logo SVGs and a tone of voice; S6 copy follows the voice |
| 30 | `brand.source new`, `brand.depth bvi`; run S4b, approve gate 1, run pass 2 | `positioning-map.svg` places the benchmarked products; `04b-visual/bvi/bvi.html` has every section of `templates/brand.md` with correct and misuse examples; `assets.md` lists every logo, icon, token and application file |

## Report back
- Which checks failed, with the exact error text.
- The contents of `logs/runs.jsonl`.
- For check 1: the exact agent names shown. If they carry a `throughline:` prefix and check 4 fails, the skills'
  `agent:` fields need that prefix.
