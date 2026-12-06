# Benchmark: open-source agent methodologies (inspiration, not adoption)

> Checked 2026-12-06 with `gh api` by a research subagent. Stars and dates are values as of that day.
> Purpose: borrow mechanics, find gaps. We are not adopting any of these wholesale.

## 1. Landscape

| Name | What it is | Relevance (1–5) | Licence |
|---|---|---|---|
| [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | Agile method with persona agents (analyst, PM, UX, architect, PO, dev) and per-skill evals | 5 | MIT (per README) |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 24 design commands + deterministic "AI slop" detector (62 rules, no LLM) | 5 | Apache-2.0 |
| [obra/superpowers](https://github.com/obra/superpowers) | Process skills: brainstorm → plan → subagent-driven dev → review; written-down model routing | 5 | MIT |
| [github/spec-kit](https://github.com/github/spec-kit) | Spec-driven dev: constitution → specify → clarify → plan → tasks → analyze | 4 | MIT |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (design) | 7 design skills: research synthesis, user research, critique, UX copy, a11y, design system, handoff | 4 | Apache-2.0 |
| [anthropics/skills](https://github.com/anthropics/skills) (`skill-creator`) | Grader / comparator agents and benchmark scripts for testing skills | 4 | per-skill |
| [product-on-purpose/pm-skills](https://github.com/product-on-purpose/pm-skills) | 68 PM skills by Triple Diamond phase, ADR skill, critic agent, tests vs no-skill baseline | 4 | Apache-2.0 |
| [wshobson/agents](https://github.com/wshobson/agents) | Large plugin marketplace, model alias per agent, `plugin-eval` | 4 | MIT |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 72 PM skills, chained commands (`/discover`, `/red-team-prd`) | 3 | MIT |
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | Persona library, 7-phase playbook, handoff templates, "Reality Checker" defaults to NEEDS WORK | 3 | MIT |
| [OneRedOak/claude-code-workflows](https://github.com/OneRedOak/claude-code-workflows) | Playwright-driven design-review subagent | 3 | MIT |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Searchable design-knowledge base | 3 | MIT |
| [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills) | 95 PM skills (component / interactive / workflow) | 3 | unverified |
| [Pimzino/claude-code-spec-workflow](https://github.com/Pimzino/claude-code-spec-workflow) | Requirements → design → tasks (stale); successor has an approval dashboard | 2 | MIT |
| [buildermethods/agent-os](https://github.com/buildermethods/agent-os) | Codebase standards, shape-spec | 2 | MIT |
| [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) | Figma MCP skills, Code Connect | 2 | none |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Rule-based UI audit (100+ rules) | 2 | none |
| [neuhai/UXAgent](https://github.com/neuhai/UXAgent) | Research code: persona agents doing browser usability tests | ref. | see repo |

## 2. Mechanics worth borrowing

| Mechanic | Seen in | How we use it |
|---|---|---|
| Durable named artifacts as stage contracts (`DESIGN.md`, `EXPERIENCE.md` = flows/states/edge cases) | BMAD, impeccable | Our artifact contract (§3 of the architecture) |
| Project context file every stage reads (`PRODUCT.md`, constitution) | impeccable, spec-kit | `PROJECT.md`: problem, constraints, design system, scope, data rules; written at S0 |
| Process scales with the work (fast lane vs full depth) | BMAD | Our lite / standard / full profiles |
| Uncertainty made visible: `[NEEDS CLARIFICATION]` markers + a cross-artifact consistency check | spec-kit | Every stage marks unknowns; S9 runs a consistency check across artifacts |
| Explicit human sign-off before execution, in short chunks | superpowers | Named gates — but we **record** them (approval in the decision log) |
| Fresh subagent per task + two-stage review (spec compliance first, then quality) | superpowers | S9 review order: trace check before heuristic/quality review |
| Model routing written down; "always specify the model"; escalate a tier after repeated failed fix loops | superpowers, wshobson | Our routing table + escalation rule, with **measurement** on top |
| Skills tested against a no-skill baseline; behavioural cases + trigger/near-miss queries | BMAD, pm-skills, superpowers, skill-creator | Each skill ships a small eval set; skill changes are justified by eval results |
| Deterministic checks alongside LLM review (lint-like detector as a hook) | impeccable, Vercel | Deterministic checks wherever possible (stats script, axe, state/copy coverage script) |
| Adversarial reviewer that defaults to "needs work"; retry cap then escalate to a human | agency-agents, pm-skills | Critic agent at S4/S9; max 3 auto-fix loops, then a human gate |
| Customisation without forking (config/presets) | BMAD, spec-kit | `method.config.yaml` per project: profile, design system, stage toggles, model overrides |
| Tool-agnostic connector placeholders (`~~design tool`) | knowledge-work-plugins | Stages name tool *categories*, not vendors |

## 3. Gaps we can fill (our differentiation)

1. **Design-specific divergence → convergence.** No repo has a structured "explore N directions → score against
   criteria → choose, with recorded rationale" stage.
2. **Traceability from evidence to screen.** Nobody links insight ID → requirement → decision ID → state/screen →
   copy key. We make that chain explicit and machine-checkable.
3. **Validation of AI output, beyond visual lint.** Missing everywhere: synthesis fidelity (every claim cites a
   source row/quote; no invented evidence), copy ↔ state coverage, prototype ↔ spec coverage. We add these as checks.
4. **A design decision log with recorded approvals.** Existing ADRs are engineering-only and approvals are
   conversational. Ours records options, evidence, AI proposal vs human decision, and AI errors caught.
5. **Measured model routing.** Existing routing is prose or static aliases. We log tokens/model per stage and run
   small bake-offs to justify the table.
6. **Synthetic pre-test as a skill.** Research code exists; no packaged, honest-by-design skill. See
   `02-synthetic-users.md`.

## 4. Adopt / wrap / build (proposed)

| Stage | Decision | Basis |
|---|---|---|
| S0 Intake & governance | Build | Nothing covers data rules + redaction for client material |
| S1 Data prep | Build | Script-first rule is ours |
| S2 Synthesis | Wrap | Output skeleton from knowledge-work `research-synthesis`; add citation-per-claim + fidelity check |
| S3 Divergent exploration | Build | Gap #1 |
| S4 Critique & selection | Build (inspired) | Rubric + critic ≠ generator; ideas from impeccable `critique`, agency-agents Reality Checker |
| S5 Flows, states, edge cases | Build (inspired) | BMAD `EXPERIENCE.md` structure; impeccable `harden` checklist |
| S6 Copy | Wrap | knowledge-work `ux-copy`; add copy-key ↔ state coverage |
| S7 Prototype | Build | Design-system-locked build + state coverage |
| S8 Synthetic test | Build | Gap #6 |
| S9 Review & QA | Wrap + build | axe (deterministic), knowledge-work `accessibility-review` / heuristic critique; our trace check |
| S10 Handoff | Wrap | knowledge-work `design-handoff` skeleton, fed from approved artifacts |
| S11 Retro | Build | Gap #5 |

"Wrap" = we write our own skill that follows a public skill's structure, with attribution. No runtime dependency on
locally installed skills, so the public plugin works for anyone.
