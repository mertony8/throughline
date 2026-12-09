# Throughline

**An evidence-traced, agent-assisted product design workflow.**
From a brief and raw research to a validated, clickable prototype and engineering handoff, with human gates,
a central decision log and per-stage model routing. Packaged as a Claude Code plugin.

> Status: v0.1.0 skeleton. Stage skills are refined during their first real run; every change is logged.

## Why

AI makes each design step faster, but one-off prompts leave no trail: you cannot tell which evidence a screen came
from, which option the AI proposed versus what the designer decided, or whether an output was ever checked.
Throughline turns the design process into stages with contracts, gates and logs:

- **Traceability.** Insight `I-` → requirement `R-` → decision `D-` → state `ST-` → copy `C-` → screen. A script
  checks the chain.
- **Human gates.** AI proposes; the designer decides at named gates. Every decision is logged, including when the
  designer overrides the AI and when an AI output was wrong.
- **Your tools, your call.** Before exploration and before the prototype, a pre-flight gate asks where design work
  happens (text, code sketches, Figma, Claude Design) and proposes a prototype stack and preview host for you to
  accept or change. Nothing is published without your yes.
- **Any design system.** Build on a public system (Material 3, HIG, Fluent…), your team's own system (Figma
  library, code package or token files), or a new visual language created in optional stage S4b, with the
  process and cost of each option explained before you choose.
- **Right model, right effort.** Each stage runs on its own subagent with a declared model and effort. The routing is
  measured with bake-offs, not assumed.
- **Validation built in.** Numbers come from scripts, not model prose. Generators never grade their own work.
  Synthetic users are grounded in real research and reported as a pre-test, never as user evidence.

## Stages

| # | Stage | Agent (model, effort) | Gate |
|---|---|---|---|
| S0 | Intake & governance | tl-intake (Sonnet 5.5, medium) | Data rules, PROJECT.md |
| S1 | Data prep | tl-data-prep (Sonnet 5.5, medium) | Script and cleaning log checked |
| S2 | Synthesis | tl-synthesis (Sonnet 5.5, high) | Scope in / out |
| S3 | Divergent exploration | tl-explorer (Fable 5.2, high) | — |
| S4 | Critique & selection | tl-critic (Opus 5.5, high) | Choose direction |
| S4b | Visual language (optional) | tl-visual (Fable 5.2, high) | Choose a visual language |
| S5 | Flows, states, edge cases | tl-spec (Opus 5.5, high) | Prune / add |
| S6 | Content | tl-copywriter (Sonnet 5.5, medium) | Tone and accuracy |
| S7 | Prototype | tl-prototyper (Opus 5.5, high) | Visual and interaction review |
| S8 | Synthetic pre-test | tl-persona-builder, tl-persona-tester (Sonnet 5.5), tl-aggregator (Haiku 5.5) | Which findings to act on |
| S9 | Review & QA | tl-reviewer (Opus 5.5, high) | Accept / fix / defer |
| S10 | Handoff | tl-handoff (Sonnet 5.5, medium) | Final read |
| S11 | Retrospective | tl-retro (Haiku 5.5, low) | — |

Profiles (`lite`, `standard`, `full`) and per-stage toggles in `method.config.yaml` decide what runs.
Details: [docs/architecture.md](docs/architecture.md).

## Quick start (5 minutes)

Throughline is a **Claude Code plugin**: a bundle of stage skills, stage agents (each pinned to a model), a logging
hook and small commands. It needs Claude Code (terminal, desktop app or IDE extension); it does not run as an
uploaded skill on claude.ai.

1. Install it once:
   ```
   /plugin marketplace add <owner>/throughline
   /plugin install throughline@throughline
   ```
2. Open Claude Code in an empty folder for your project and type `/throughline:throughline`
   (plugin skills are namespaced), or simply say "start a Throughline project".
3. Answer about five questions: what you are designing, your brief (or none: it helps you draft one), what
   research you have, whether any of it is confidential, how deep to go, and which design system to use.
   It replies in the language you write in.
4. It explains the journey (phases, where you decide, what you get), sets the project up and asks to start S0.
   Keep **STATUS.html** (in the project folder) open beside the chat: it shows every stage, what is waiting for
   you, open questions and decisions, and updates itself. From then on:

| You type | What happens |
|---|---|
| `/throughline:throughline next` | Runs the next stage on its own subagent and model |
| `/throughline:throughline gate S2` | Shows the stage output and asks you to decide; the decision is logged |
| `/throughline:throughline status` | Where the project stands |
| `/throughline:throughline bake-off S2 sonnet opus` | Runs a stage on two models and compares them blind |
| `/throughline:throughline help` | Short explanation |

Do not set `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`: it overrides the per-stage models.

**Other tools (Cursor, Copilot, Codex…).** The method's core is plain files: stage skills in the open Agent Skills
format, templates and Python commands (copied into each project as `python3 .throughline/bin/tl-*`). Claude Code is
the supported runtime today; per-stage model routing and automatic run logging are Claude Code features. Adapters
for other tools are planned after the first full case run.

## Commands (on PATH when the plugin is enabled)

| Command | What it does |
|---|---|
| `tl-init` | Create a project workspace (onboarding runs it for you) |
| `tl-config` | Read or set one value in `method.config.yaml` |
| `tl-contrast` | WCAG contrast ratios for a token file or a colour pair |
| `tl-gate-review` | The review page `<stage>/review.html` from the agent's `review.json`: decisions with the recommended option, glance tiles (checked against their source), watch-outs, then folded visual detail (cards, bars, compare, flow, S2 matrix) and every document rendered for reading; prints a short brief for the chat |
| `tl-scan-names` | Suggest redaction candidates (names, emails, phones) from `inputs/` |
| `tl-redact` | Deterministic redaction of listed terms into `inputs/redacted/` |
| `tl-log-decision` | Append a decision (incl. `ai-error`) to `logs/decisions.jsonl` |
| `tl-approve` | Mark an artifact approved at a human gate |
| `tl-status` | Stage states, pending gate, decisions; rewrites `STATUS.html` |
| `tl-trace-check` | Requirement → state → copy → prototype coverage |
| `tl-render-logs` | `DECISIONS.md` and `RUNS.md` from the logs |
| `tl-check-public` | Block client terms from this public repo before publishing |
| `tl-log-run` | Hook: one line per Throughline subagent run in `logs/runs.jsonl` (time and all tokens by model, from the subagent's transcript); `--backfill` recovers runs and main-session activity from the session transcripts when the hooks were not loaded |
| `tl-log-activity` | Hook: a timestamp per human message and per main-session reply in `logs/activity.jsonl` (never the text) |
| `tl-time` | Active time per stage (AI runs vs human and main session), breaks over 30 min left out; writes `logs/TIME.md` |
| `tl-clock` | Optional manual `in` / `out` marks for the time count |

## Data handling

Client material stays in a private project workspace. The plugin repo never contains it. Redaction happens before
any stage reads an input. `tl-check-public` fails if a forbidden term (kept in a gitignored list) appears here.

## Credits

Mechanics borrowed, with thanks, from BMAD-METHOD, impeccable, superpowers, spec-kit, Anthropic's
knowledge-work-plugins and skills, pm-skills and agency-agents. See [docs/research/01-benchmark.md](docs/research/01-benchmark.md).
The method's own decisions are in [decisions/method-decisions.jsonl](decisions/method-decisions.jsonl).

## Licence

[MIT](LICENSE).
