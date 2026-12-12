# Methodology architecture

> Kept in step with the plugin version (see [CHANGELOG.md](../CHANGELOG.md)). Name: Throughline (see §9). Written in English because the repo is public.
> Nothing in this folder may contain client material. Case data lives in a separate private workspace.

## 1. What this is

A repeatable, agent-assisted workflow that takes a product brief plus raw research and produces a validated,
clickable prototype and engineering handoff. It is packaged as a Claude Code plugin (skills + subagents + hooks +
templates), so the same pipeline can be run on any new brief.

Design principles:

1. **Stages with contracts.** Every stage has defined inputs, a defined output artifact and a definition of done.
   A stage never reads another stage's scratch work, only its approved output.
2. **Human gates where judgment lives.** AI proposes; the designer decides at named gates. Every gate writes a
   decision to the central log.
3. **Numbers come from code, not from the model.** Any count, percentage or statistic is produced by a script the
   model writes and the human checks.
4. **Generator ≠ critic.** The model that produces an option never scores it. Critique runs on a different model
   and/or with a different brief, to reduce self-preference bias.
5. **Right model, right effort.** Each stage declares the model and effort it runs on, with a reason. The routing
   is a hypothesis that gets measured (§4).
6. **Everything is logged.** Runs (model, tokens, time) and decisions (options, choice, rationale, evidence) are
   appended to two central logs.
7. **Configurable depth.** Stages can be switched on or off per project through a profile (lite / standard / full),
   because not every project needs every stage.

## 2. Pipeline

| # | Stage | Purpose | Main output artifact | Human gate |
|---|---|---|---|---|
| S0 | Intake & governance | Classify inputs, redact named people, set scope boundaries and data rules | `00-intake/intake.md` (+ redaction report) | Approve what may go to which tool |
| S1 | Data prep | Clean and analyse quantitative data with a script | `01-data/clean.csv`, `analysis.py`, `stats.md` | Check script logic and anomalies |
| S2 | Synthesis | Insights, needs, tensions, requirements traceability | `02-synthesis/insights.md`, `requirements.yaml` | **Scope decision** (in/out) |
| S3 | Benchmark and divergent exploration | 3+ comparable products with sources, new-idea proposals, 3+ distinct concept directions | `03-concepts/benchmark.md`, `new-ideas.md`, `concept-{a,b,c}.md` | — (new ideas decided at S4) |
| S4 | Concept critique & selection | Rubric scoring by an independent critic + synthetic-user reactions | `04-selection/scorecard.md` | **Pick a direction** |
| S4b | Brand and visual language (optional, when `brand.source` or `design_system.source` is `new`) | New brand: positioning against the S3 benchmark with a map, attributes, name candidates, logo concepts, tone of voice; with `brand.depth: bvi` a second pass builds the full brand visual identity (`templates/brand.md`). New visual language: 2–3 token sets with a sample screen each; contrast computed by `tl-contrast` | `04b-visual/brand.md`, `positioning-map.svg`, `logo-*.svg`, `bvi/` (`bvi.html`, `assets.md`, `assets/`), `visual-language.md`, `tokens-{a,b,c}.json` | **Choose the brand** (then the BVI), **pick a visual language** |
| S5 | Information architecture, flows, states, edge cases | Sitemap and navigation model, flow map, state machine, edge-case catalogue | `05-spec/ia.md`, `ia.html`, `flows.md`, `states.yaml`, `edge-cases.md` | IA; prune / add cases |
| S6 | Content | Copy deck tied to states | `06-copy/copy-deck.yaml` | Tone and accuracy sign-off |
| S7 | Prototype | Coded clickable prototype on a public design system | `07-prototype/` (+ preview URL) | Visual and interaction review |
| S8 | Synthetic usability test | Task-based runs of grounded personas against the prototype | `08-usertest/report.md`, run transcripts | Decide which findings to act on |
| S9 | Review & QA | Requirements trace check, accessibility (automated + agent), review against Nielsen's ten heuristics with a coverage table (`tl-heuristic-check`) | `09-review/findings.md` | Accept / fix / defer each finding |
| S10 | Handoff | Engineering notes (states, edge cases, copy, interactions) and the chosen package: deck, service blueprint, Figma handoff | `10-handoff/engineering-notes.md` → PDF, `deck/`, `service-blueprint.*`, `figma-handoff.md` | Package (before), final read |
| S11 | Retrospective | Time, tokens, cost, defects caught per gate, vs manual baseline; optional video script at the length the user chose, in their voice | `11-retro/metrics.md`, `video-script.md` | — (video question before) |

Loops: S8 and S9 findings can send the work back to S5–S7. Each loop creates a new artifact version (§6).

## 3. Artifact contract (every stage)

Each output file starts with a frontmatter block:

```yaml
---
stage: S2-synthesis
artifact: insights
version: 2              # increments on every regeneration; old versions are kept
status: draft | in-review | approved | superseded
method_version: 0.3.0   # plugin version that produced it
inputs:                 # what it was built from (paths + version)
  - 01-data/stats.md@v1
  - inputs/research_notes.md
produced_by:
  skill: synthesize-research@0.2.0
  model: claude-sonnet-5-5
  effort: high
approved_by: human       # set only at a gate
decisions: [D-004, D-005]
---
```

Rules: a stage only consumes inputs with `status: approved`. Regenerating never overwrites; it writes `vN+1` and
marks the old one `superseded`.

## 4. Model routing (hypothesis to be measured)

Prices (Anthropic API, per 1M tokens, input / output): Fable 5.2 $8 / $40 · Opus 5.5 $4 / $20 ·
Sonnet 5.5 $2 / $10 · Haiku 5.5 $0.10 / $0.50 (≤100K-token prompts).

| Stage | Model | Effort | Why |
|---|---|---|---|
| Orchestrator (main session) | Opus 5.5 | medium | Routing, gate handling, light reasoning |
| S0 Intake | Sonnet 5.5 | medium | Writes PROJECT.md and scope; the redaction itself is a deterministic script |
| S1 Data prep (writes the script) | Sonnet 5.5 | medium | Correct code matters, task is well specified |
| S2 Synthesis | Sonnet 5.5 | high | Structured reasoning over small inputs |
| S3 Divergent exploration | Fable 5.2 | high | Highest-leverage creative step, low token volume |
| S4 Critique & selection | Opus 5.5 | high | Must be a different model from S3 (generator ≠ critic) |
| S4b Brand and visual language | Fable 5.2 | high | Divergent creative step like S3; contrast numbers come from a script |
| S5 IA, flows, states, edge cases | Opus 5.5 | high | Exhaustive, systematic reasoning |
| S6 Copy | Sonnet 5.5 | medium | Well-constrained writing against rules |
| S7 Prototype build | Opus 5.5 | high | Multi-file coding |
| S8 Persona runs (× N, parallel) | Sonnet 5.5 | medium | Many parallel runs; volume dominates cost |
| S8 Aggregation | Haiku 5.5 | low | Counting and tabulating transcripts |
| S9 Heuristic review | Opus 5.5 | high | Judgment |
| S9 Trace check | Sonnet 5.5 | medium | Checklist work |
| S10 Handoff | Sonnet 5.5 | medium | Assembly of approved artifacts |
| S11 Retro | Haiku 5.5 | low | Log aggregation |
| S11 Walkthrough video script (optional) | Sonnet 5.5 | low (tl-retro's) | Writing in the user's voice |

How the routing is validated:

- For 2–3 stages (proposed: S2, S3, S5), run the same input on two models once and compare quality against the
  stage's rubric versus cost. Record the result as a decision. This is the "evaluate and select between AI outputs"
  evidence, applied to the method itself.
- Check the cheaper option first: a stronger model at lower effort sometimes beats a weaker model at high effort.
- Note: on a Claude subscription the cost shows up as usage-limit consumption, not dollars. Routing still matters,
  and the run log records tokens so dollar equivalents can be computed.

How Claude Code enforces it (checked against the Claude Code docs, 2026-12-06):

- A skill's `model` field does **not** change the model when Claude invokes the skill inside the main session; the
  session keeps its model. So stage routing cannot rely on skill frontmatter alone.
- Pattern used here: each stage = one **subagent** (`agents/<stage>.md`) with explicit `model` (full ID, e.g.
  `claude-sonnet-5-5`, for reproducibility, since aliases resolve differently per provider) and `effort`.
  The stage's skill runs with `context: fork` + `agent: <stage>`, so it executes inside that subagent.
- Subagents do not see the parent conversation: every stage skill must be self-contained and read its inputs from
  approved artifacts on disk. This matches the artifact-contract rule (§3).
- `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` overrides all per-agent models; the README must warn users not to set it.
- Token and time capture: a `PostToolUse` hook on the Agent, Task and Skill tools (stages run as forked skills,
  so a hook on the Agent tool alone never fires for them) reads each Throughline subagent's own transcript next to
  the session transcript (`<session>/subagents/agent-<id>.jsonl` and `.meta.json`) and appends one line to
  `logs/runs.jsonl`: start, end, active duration, tokens per model including cache reads and writes, tool uses.
  Only timestamps, models and counts are read. `tl-log-run --backfill` does the same for earlier sessions.
  For authoritative billing use OpenTelemetry (`claude_code.token.usage`, `claude_code.cost.usage`) or `/usage`.
- Activity capture: `UserPromptSubmit` and `Stop` hooks append a timestamp and the current stage (never the text)
  to `logs/activity.jsonl`. `tl-time` puts runs, activity and decisions on one timeline and counts active time,
  leaving out gaps over 30 minutes as breaks.

## 5. Central logs

Two append-only JSONL files in the project workspace, plus rendered Markdown views.

**`logs/decisions.jsonl`** — one line per decision (human or AI-proposed, human-approved):

```json
{"id":"D-007","ts":"2026-01-15T10:42:00Z","stage":"S4","title":"Choose concept direction",
 "options":["A","B","C"],"chosen":"A",
 "rationale":"Best fit to the two highest-ranked insights; B repeats the overload problem users reported",
 "evidence":["02-synthesis/insights.md#I-2","04-selection/scorecard.md"],
 "proposed_by":"ai:opus-5-5","decided_by":"human","ai_overridden":false,
 "reversible":true,"supersedes":null}
```

**`logs/runs.jsonl`** — one line per subagent run: agent, model, effort, tokens per model, active duration, tool
uses. Appended automatically by a hook, so it never depends on the model remembering. A run that grew after it was
logged (a resumed agent) gets a new line with the same `agent_id`; readers keep the last one.

**`logs/activity.jsonl`** — a timestamp per human message and per main-session reply, with the stage. No text.

**`logs/TIME.md`** — active time per stage from `tl-time`.

Rendered views: `DECISIONS.md` (table) and `RUNS.md` (cost/time per stage) are generated from the JSONL.

Special decision types worth tagging: `scope`, `selection`, `ai-error` (an AI output that was wrong or unsuitable,
how it was caught and what was done), `model-routing`, `skill-change`.

## 6. Versioning

| What | How |
|---|---|
| Methodology (plugin) | SemVer in `plugin.json`; `CHANGELOG.md`; git tags `v0.1.0`…; installed through a GitHub marketplace |
| Each skill | `version` in its frontmatter metadata; bumped when its prompt or contract changes; change reason in CHANGELOG |
| Project artifacts | `vN` in frontmatter + git commit per gate; never overwritten |
| Prototype | git tag per reviewed version, one preview URL per tag |
| Link between them | Every artifact records `method_version` and `skill@version`, so any output can be traced to the exact prompt that made it |

Improving a skill after a case run (v0 → v1) is the expected path and is itself logged as a `skill-change` decision.

## 7. Reusing existing skills

For each stage: **adopt** (use a public skill as is), **wrap** (call it with our contract and rules around it) or
**build** (write our own). Constraints:

- The repo is public, so it cannot depend on skills that only exist on one machine. Dependencies must be public and
  licence-compatible, or vendored with attribution.
- Stage profiles decide what runs: `lite` (S0–S2, S5–S7, S10), `standard` (+ S3, S4, S9, S11), `full` (+ S8
  synthetic testing). S4b runs in any profile when `design_system.source` or `brand.source` is `new`.

Per-stage adopt / wrap / build decisions and the mechanics borrowed from other repos are in
`docs/research/01-benchmark.md` (§2 and §4). Summary: S2, S6, S10 wrap the structure of Anthropic's public design
skills; S9 combines axe with our own checks; everything else is built, because those are the gaps in existing work
(divergent exploration, evidence → screen traceability, AI-output validation, recorded design decisions, measured
model routing, synthetic pre-test).

Borrowed into this architecture:

- `PROJECT.md` context file written at S0 and read by every stage (impeccable, spec-kit).
- `[NEEDS CLARIFICATION]` markers in every artifact + a cross-artifact consistency check at S9 (spec-kit).
- Review order: spec/trace compliance first, then quality (superpowers).
- Max 3 automatic fix loops, then a human gate (agency-agents).
- Each skill ships a small eval set and is compared against a no-skill baseline (BMAD, pm-skills, skill-creator).
- Per-project `method.config.yaml`: profile, design system, stage toggles, model overrides (BMAD, spec-kit).

Traceability IDs used across artifacts: `I-` insight, `R-` requirement, `D-` decision, `ST-` state, `C-` copy key,
`EC-` edge case, `F-` finding. A deterministic script checks the chain (every requirement → at least one state;
every state → copy; every state → present in the prototype).

## 8. Synthetic user testing

Decision (proposed): **build in-house, no extra tool.** Full reasoning and sources in
`docs/research/02-synthetic-users.md`.

- Personas are **grounded**: built only from real research rows, each field cited. No invented demographics.
- Edge personas on purpose (sceptic, time-pressured, screen-reader, keyboard-only, low vision, non-native speaker)
  to counter the known positivity bias and mode collapse.
- One isolated subagent per persona, acting only through a browser (accessibility tree + screenshots), with a
  think-aloud protocol, competence limits and a forced-critique debrief.
- Used twice: lightly at S4 (concept reactions, past-behaviour questions) and fully at S8 (task-based runs on the
  prototype).
- Reported as a **synthetic pre-test**: hypotheses and likely defects to validate with real users, never as user
  evidence. This limit is part of the method's honesty and will be stated in the handoff.

## 9. Naming

"DesignOps" usually means running a design team (tools, process, people). "Product development ops" would include
engineering delivery, which this does not cover. The pipeline ends at engineering handoff, so a design-centred name
fits best. Suggested positioning line: *"an evidence-traced, agent-assisted product design workflow"*, filed under
DesignOps.

Name candidates considered (Throughline was chosen):

- **Throughline**: the traceability chain from evidence to screen is the differentiator.
- **Design Relay**: stages hand off approved artifacts like a relay baton.
- **Brief-to-Build**: says exactly what it does; less distinctive.
