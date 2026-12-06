# Research: synthetic users for a user-testing stage

> Collected 2026-12-06 by a research subagent, summarised here. Links have not all been opened by hand yet:
> spot-check every citation before it goes into a public README.

## Question

Can the methodology include "user testing" with synthetic users, do we need an extra tool, and how do we do it
credibly?

## Options

| Option | What it is | Fit | Confidentiality |
|---|---|---|---|
| Synthetic Users (syntheticusers.com) | AI interviews, concept tests, RAG-grounded on your transcripts | Interview-centric; not prototype usability. ~$40–63 per interview (vendor) | Research data must be uploaded |
| Uxia (uxia.app) | AI testers on Figma prototypes or live URLs; a11y checks; human panel option | Closest to what we need | Prototype + research data uploaded |
| UXAgent (github.com/neuhai/UXAgent, MIT) | Research code: LLM persona agents drive Playwright; fast/slow loops, memory, agent interviews | Good architecture reference; research-grade (one task, click/type only, few commits) | Local; supports Anthropic |
| TinyTroupe (Microsoft, MIT) | Persona/focus-group simulation, no browser | Useful idea: statistical checks of simulated vs real survey answers | OpenAI/Azure only |
| Persona Hub (Tencent) | Web-derived generic personas | Not grounded in our users; data is non-commercial licence | — |
| browser-use / Playwright MCP / Chrome tool | Browser automation plumbing | What our persona agents would click with | Local |

## What the evidence says

- **Too positive, too competent.** NN/g (Rosala & Moran, 2024, nngroup.com/articles/synthetic-users/): synthetic
  users claimed to finish what real users abandoned and gave vague, favourable concept feedback. LLM agents complete
  tasks more often and more optimally than humans (arXiv 2512.03568).
- **Mode collapse.** Synthetic answers cluster on far fewer distinct themes than human answers, so the long tail
  disappears (NN/g, synthetic vs human respondents).
- **Click-level realism is poor** (arXiv 2503.20749).
- **Grounding helps a lot.** Agents built from real interviews reproduced those people's survey answers much better
  than generic personas (arXiv 2411.10109). Invented persona detail makes simulations more homogeneous and biased
  (arXiv 2503.16527).
- **Inspection is where LLMs are strong.** LLM heuristic evaluation found as many or more issues than small expert
  panels, especially layout (arXiv 2507.02306).
- **Net:** good at catching broken flows, unclear copy, missing affordances and accessibility blockers. Bad at
  predicting preference, desirability, priority, rare behaviour and real emotion.

## Decision (proposed)

**Build in-house; no extra tool.** Claude Code subagents + a browser tool cover it, keep client material off
third-party servers, and paid tools share the same validity limits. Reconsider a vendor only if non-technical
stakeholders need to run tests themselves or a mixed AI/human panel is required.

**Positioning:** this stage is a *synthetic pre-test*. Its output is a list of hypotheses and likely defects to fix
before, and to focus, testing with real users. It is never reported as user evidence.

## Recipe (to become the stage's skill)

1. **Grounded persona cards** built only from real research rows, each field citing its source and carrying a
   confidence level. Fields: goals/jobs, context of use, literacy, own vocabulary (verbatim quotes), workarounds,
   pain points, stakes, constraints (time, accessibility, language), trust attitude, "would NOT do / know",
   evidence links.
2. **Deliberate edge coverage** against positivity: sceptic, time-pressured context, novice/low literacy,
   screen-reader user (navigates the accessibility tree only), keyboard-only, low vision at 200% zoom, non-native
   speaker, careless input.
3. **Isolation.** One subagent per persona, no shared context, no design rationale. Only the card, a scenario and
   tasks. 2–3 runs per persona; report variance.
4. **Think-aloud protocol through the browser only** (no source reading): per step "what I see / expect / do and
   why / confidence 1–5". Competence limits: click budget, give up after 2 failed attempts, no URL manipulation.
5. **Metrics:** task success (full/partial/fail), steps vs optimal path, backtracks, dead ends, ease rating with
   reason, confusion quotes. Screenshots/traces as evidence.
6. **Forced critique:** debrief "3 moments you would most likely give up; what would make you not trust this?";
   a red-team agent challenges any "all good" run; generic praise is banned.
7. **Triangulate** with the heuristic review and automated accessibility checks (axe). Rank an issue higher when
   several methods find it.
8. **Honest report:** per finding: persona, evidence, severity, confidence, "validate with real users by ___".
   No percentages presented as user metrics.
9. **Concept stage (no prototype yet):** same personas, questions about past behaviour ("last time you…"), not
   "would you use this?". Treat preference signals as weakest.
