# Throughline

**An evidence-traced, agent-assisted product design workflow for Claude Code.**
From a brief and raw research to a checked, clickable prototype and engineering notes. AI agents do the stage
work, each on its own model; you decide at every gate; every decision, override and AI mistake is logged.

![version 0.20.1](https://img.shields.io/badge/version-0.20.1-4f46e5) ![MIT licence](https://img.shields.io/badge/licence-MIT-15803d) ![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-14161a)

![The Throughline workflow: brief and research go through four phases of stages (understand, shape, build and check, hand off), each run by its own agent and model, with a decision gate after most stages, to a clickable prototype and engineering notes, plus the presentation, service blueprint, Figma handoff or brand guidelines you choose. A decision log, a trace chain and a status page run underneath.](docs/images/throughline-flow.svg)

## Why

AI makes each design step faster, but one-off prompts leave no trail: you cannot tell which evidence a screen came
from, which option the AI proposed and which the designer chose, or whether an output was ever checked.
Throughline turns the design process into stages with contracts, gates and logs.

### You stay in control

- **You decide, the AI proposes.** Each stage ends at a gate with a short review page: the decisions to make, the
  AI's recommendation and why, and what could change it. Approve, change or send it back. When you overrule the AI,
  or catch it being wrong, that goes in the log.
- **Your tools and design system.** You choose where design work happens (text, code sketches, Figma,
  Claude Design), the stack, and a public design system, your team's own or a new visual language. Nothing is
  published without your yes.
- **Open questions name who can answer them:** users, stakeholders or the team. None of them blocks the next stage.

### Evidence you can check

- **Traceability.** Insight `I-` → requirement `R-` → state `ST-` → copy `C-` → screen `IA-`. A script, not the
  model, checks the chain, down to which requirements each prototype state covers.
- **Numbers come from scripts.** Survey analysis, contrast, trace and heuristic coverage, time and cost are
  computed, not written by a model. Generators never grade their own work.
- **Measured, not claimed.** Active time per stage (breaks left out), tokens and estimated cost per agent run, and
  every AI error caught, so you can compare the workflow with how you would work without it.
- **Right model, right effort.** Each stage runs on its own subagent with a declared model and effort: Fable for
  divergent work, Opus for specs, prototypes and review, Sonnet for synthesis and copy, Haiku for tallying.
- **Honest about synthetic users.** The optional pre-test uses personas grounded in your research and reports its
  findings as hypotheses to test with real people, never as user evidence.

### Design quality built in

- **Looks outside before it invents.** S3 benchmarks at least three comparable products, one from another domain,
  with sources, and proposes new ideas nobody asked for; you decide at S4 which to take.
- **Structure before flows.** S5 starts with the information architecture: sections, screens, navigation and labels
  in the users' words. Every state sits on a screen and every screen has a state.
- **Heuristics and accessibility while designing, not only after.** S5, S6 and S7 each end with a check against
  Nielsen's ten heuristics and the latest WCAG at AA (2.2 today), mapped to the laws that apply, such as the ADA.
  S9 reviews all ten with a coverage table and notes which stage each issue slipped through.
- **A brand when there is none.** For a new product, S4b positions it against the benchmark and drafts attributes,
  names, logo concepts and a tone of voice; with `brand.depth: bvi` it builds a full brand visual identity
  (logo system, colour and type, icons, art direction, applications). An existing brand is followed, not redesigned.
- **Clean generated code.** Prototypes and scripts share one code style: nothing written twice, parametric
  components, values from tokens and the copy deck. `tl-code-check` measures it.

## What you get

- A **clickable prototype** on your design system, every state reachable, checked for accessibility.
- **Engineering notes**: states, edge cases, copy and interactions, as PDF or Word.
- **Whatever else you choose before S10** (asked late on purpose, since needs change on the way): a presentation
  with the sections, audience and length you pick, a service blueprint, a Figma handoff package (components, auto
  layout, variables), brand guidelines with an asset pack.
- A **retrospective** with time, tokens, cost and defects caught per stage, and, if you want one, a walkthrough
  video script in your own voice at the length you choose.
- The **decision log** (`DECISIONS.md`) and run log (`RUNS.md`) behind all of it.

## What you see

**STATUS.html** sits in the project folder and updates itself after every stage and decision: where the project
is, what is waiting for you, what each stage concluded and what it cost. Light and dark, one click.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/status-dark.png">
  <img alt="STATUS.html for a demo project: a journey strip of thirteen stage dots grouped into four phases, eight done and the prototype stage waiting for a decision, tiles for active time, agent runs and cost, decisions, AI errors and open questions, then one row per stage with its summary and decisions." src="docs/images/status-light.png">
</picture>

Each stage also writes **review.html** in the same look: the decisions with the recommended option and why, up to
four key figures (each checked against the file it cites), what to watch out for, and the full outputs folded
underneath. You read it in a minute and decide in the chat.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/review-dark.png">
  <img alt="The review page of stage S4 for the demo project: two decisions, which direction to build and which new ideas to take, each with the recommended option highlighted and a one-line why; four key figures with their source files; two watch-outs ranked high and medium." src="docs/images/review-light.png">
</picture>

<sub>Demo project with made-up data.</sub>

## Stages

| # | Stage | Agent (model, effort) | Gate |
|---|---|---|---|
| S0 | Intake & governance | tl-intake (Sonnet 5.5, medium) | Data rules, accessibility laws, PROJECT.md |
| S1 | Data prep | tl-data-prep (Sonnet 5.5, medium) | Script and cleaning log checked |
| S2 | Synthesis | tl-synthesis (Sonnet 5.5, high) | Scope in / out |
| S3 | Benchmark, new ideas, divergent exploration | tl-explorer (Fable 5.2, high) | — (new ideas are decided at S4) |
| S4 | Critique & selection | tl-critic (Opus 5.5, high) | Choose direction and new ideas |
| S4b | Brand (optional, new products) and visual language (optional) | tl-visual (Fable 5.2, high) | Choose the brand, then the visual language |
| S5 | Information architecture, flows, states, edge cases | tl-spec (Opus 5.5, high) | Approve the IA; prune / add |
| S6 | Content | tl-copywriter (Sonnet 5.5, medium) | Tone and accuracy |
| S7 | Prototype | tl-prototyper (Opus 5.5, high) | Visual and interaction review |
| S8 | Synthetic pre-test | tl-persona-builder, tl-persona-tester (Sonnet 5.5), tl-aggregator (Haiku 5.5) | Which findings to act on |
| S9 | Review & QA: trace, accessibility, Nielsen's 10 heuristics | tl-reviewer (Opus 5.5, high) | Accept / fix / defer |
| S10 | Handoff: engineering notes plus the package you choose at the end (deck, service blueprint, Figma handoff) | tl-handoff (Sonnet 5.5, medium) | Package before, final read after |
| S11 | Retrospective, optional walkthrough video script in your voice | tl-retro (Haiku 5.5, low; Sonnet 5.5 for the video script) | — (asks about the video first) |

Profiles (`lite`, `standard`, `full`) and per-stage toggles in `method.config.yaml` decide what runs.
Details: [docs/architecture.md](docs/architecture.md).

## Quick start

Throughline is a **Claude Code plugin**: stage skills, stage agents (each pinned to a model), logging hooks and small
Python commands (standard library only). It needs Claude Code (terminal, desktop app or IDE extension) and
Python 3.9+. It does not run as a plugin on claude.ai.

1. Install it once, in Claude Code:
   ```
   /plugin marketplace add mertony8/throughline
   /plugin install throughline@throughline
   ```
2. Open Claude Code in an empty folder for your project and type `/throughline:throughline`, or say
   "start a Throughline project".
3. Answer a few questions, one at a time: what you are designing and for which platform, your brief (or none: it
   helps you draft one) and what it asks you to deliver, what research you have, whether any of it is confidential
   (names are redacted before any stage reads them), how deep to go, how you would do it without AI (for the
   comparison at the end), whether the product has a brand, and which design system to use. It replies in the
   language you write in.
4. Open **STATUS.html** beside the chat and work stage by stage:

| You type | What happens |
|---|---|
| `/throughline:throughline next` | Runs the next stage on its own subagent and model |
| `/throughline:throughline gate S2` | Builds the review page and asks you to decide; the decision is logged |
| `/throughline:throughline status` | Where the project stands |
| `/throughline:throughline bake-off S2 sonnet opus` | Runs a stage on two models and compares them blind |
| `/throughline:throughline help` | Short explanation |

**Updating.** `claude plugin update throughline@throughline` (or **Manage plugins** in the desktop app), then open a
**new session**: a running session keeps the version it started with. `claude plugin list` shows the version in
use; STATUS.html shows it in its footer and warns when a stage ran without its own agent.

Do not set `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`: it overrides the per-stage models.

**Other tools (Cursor, Copilot, Codex…).** The core is plain files: skills in the open Agent Skills format,
templates and Python commands (also copied into each project as `python3 .throughline/bin/tl-*`). Per-stage model
routing and automatic logging are Claude Code features today.

## Commands (on PATH when the plugin is enabled)

| Command | What it does |
|---|---|
| `tl-init` | Create a project workspace (onboarding runs it for you) |
| `tl-config` | Read or set one value in `method.config.yaml` |
| `tl-contrast` | WCAG contrast ratios for a token file or a colour pair |
| `tl-gate-review` | The review page `<stage>/review.html` from the agent's `review.json`, in the STATUS look: decisions with the recommended option, glance tiles (checked against their source), watch-outs, then folded visual detail (cards, bars, compare, flow, S2 matrix) and every document rendered for reading; prints a short brief for the chat |
| `tl-scan-names` | Suggest redaction candidates (names, emails, phones) from `inputs/` |
| `tl-redact` | Deterministic redaction of listed terms into `inputs/redacted/` |
| `tl-log-decision` | Append a decision (incl. `ai-error`) to `logs/decisions.jsonl` |
| `tl-approve` | Mark an artifact approved at a human gate |
| `tl-status` | Stage states, pending gate, decisions; rewrites `STATUS.html`. `--as-of <time> --label <name>` writes a fixed snapshot of the logs up to that time (for example as submitted) |
| `tl-trace-check` | Requirement → state → copy → prototype coverage, and every state on an IA screen and every screen with a state |
| `tl-render-logs` | `DECISIONS.md` and `RUNS.md` from the logs |
| `tl-check-public` | Block client terms from this public repo before publishing |
| `tl-log-run` | Hook: one line per Throughline subagent run in `logs/runs.jsonl` (time and all tokens by model, from the subagent's transcript); `--backfill` recovers runs and main-session activity from the session transcripts when the hooks were not loaded |
| `tl-log-activity` | Hook: a timestamp per human message and per main-session reply in `logs/activity.jsonl` (never the text) |
| `tl-time` | Active time per stage (AI runs vs human and main session), breaks over 30 min left out; writes `logs/TIME.md`; `--as-of <time>` prints the figures up to that time |
| `tl-clock` | Optional manual `in` / `out` marks for the time count |
| `tl-code-check` | Lines, comment share and duplicated blocks in the code a stage wrote (S1, S7, S9 use it) |
| `tl-heuristic-check` | Coverage of Nielsen's ten heuristics (HE-1 to HE-10) in the S9 findings |

## Data handling

Client material stays in a private project workspace. The plugin repo never contains it. Redaction happens before
any stage reads an input. S3's benchmark searches the web with generic public terms only, never project material;
set `workbench.benchmark` to `knowledge` or `off` when the data rules forbid web access. `tl-check-public` fails if a forbidden term (kept in a gitignored list) appears here.

## Status and feedback

Throughline has been used end to end on one full product design case with real research material (confidential,
so not included here); every fix it led to is in the [changelog](CHANGELOG.md) and in the method's own decision
log. The version is on the badge at the top. Stage skills are still being refined, so expect rough edges.

Feedback is very welcome: open an [issue](https://github.com/mertony8/throughline/issues) for a bug, a confusing
step or an idea, and say which stage and version you were on. Never paste client material into an issue.

## Credits

Mechanics borrowed, with thanks, from BMAD-METHOD, impeccable, superpowers, spec-kit, Anthropic's
knowledge-work-plugins and skills, pm-skills and agency-agents. See [docs/research/01-benchmark.md](docs/research/01-benchmark.md).
The method's own decisions are in [decisions/method-decisions.jsonl](decisions/method-decisions.jsonl).

## Licence

[MIT](LICENSE).
