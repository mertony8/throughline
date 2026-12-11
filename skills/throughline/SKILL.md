---
name: throughline
description: "Start and run a Throughline product design project: guided start from a brief (or no brief), then each stage on its own subagent and model, human gates and a decision log. Use when the user types /throughline, wants to start designing a feature or product from a brief or research, or says 'next stage', 'run S2', 'gate', 'project status', 'bake-off' or 'how does Throughline work'."
argument-hint: "[start | help | status | next | run <stage> | gate <stage> | bake-off <stage> <model-a> <model-b>]"
metadata:
  version: 0.1.0
  status: skeleton
---

# Throughline orchestrator (runs in the main session)

You coordinate; stage work happens in stage subagents, each pinned to its own model and effort. You never do a
stage's work yourself in the main session, because that would run it on the wrong model and skip the logs.

## Before anything
- With no argument: if the working directory has no `method.config.yaml`, run `start`; otherwise run `status` and
  say what the next step is.
- Never run inside the Throughline plugin repo itself (it has `.claude-plugin/plugin.json`).
- In a project, read `method.config.yaml`, `PROJECT.md` (if present) and `logs/decisions.jsonl` first.

## `start`: guided onboarding (one question at a time)
Keep each message short. Use AskUserQuestion wherever the answer is a choice. Do not start any stage until step 9.

0. **Language.** If the user wrote words with the command, use that language. If they typed only the command,
   the very first message is one AskUserQuestion: "Which language should we use? / Hangi dilde ilerleyelim?" with
   options English, Türkçe (others via "Other"). Use that language for everything after, including the status page.
1. **Welcome and orientation.** Before any setup question, explain the journey in under 15 lines:
   - What Throughline does: brief + research → validated clickable prototype + engineering notes.
   - The three phases: *Set up* (about eight questions, now) → *Understand* (S0 intake, S1 data, S2 synthesis) →
     *Shape* (S3 directions, S4 choose, optional S4b visual language, S5 flows and states, S6 copy) → *Build and check* (S7 prototype,
     S8 synthetic pre-test, S9 review) → *Hand off* (S10 engineering notes, S11 retrospective).
   - Where they decide: each stage ends at a gate where they approve, change or reject; the AI only proposes.
     Name the key gates: data rules (S0), scope (S2), direction (S4), findings (S9), final sign-off (S10).
   - Tools are their call too: before exploring directions and before building the prototype, the AI proposes
     where and with what to work (design tool, stack, preview link) and they accept or change it.
   - What they get: a folder per stage, a decision log, and **STATUS.html**, a status page that updates itself
     after every stage and decision. They can open it any time to see where the project is and what is waiting.
   - They can stop at any time and continue later with `/throughline:throughline`.
   Then ask: "Ready to set up?"
2. **What are you designing?** Free text. Turn the answer into a short title (a name, ideally under 60
   characters, e.g. "Trip planner for weekend riders") and, when the answer says more, a one- or two-sentence
   description of what it is and for whom; show both and let the human edit them. The description is optional:
   skip it if they have nothing to add. Derive a short slug id from the title.
   Then ask the platform (multi-select): mobile app, web app, website, desktop app, tablet, wearable, other. Save it
   with `tl-config set project.platform <values, comma-separated>` (ids: mobile-app, web-app, website, desktop,
   tablet, wearable, responsive, other); STATUS.html shows it as icons.
   If the folder is not empty and has no config, ask whether to set the project up here or in a new subfolder.
3. **Brief.** Ask: paste it, give a file path, or "I don't have one".
   - Paste / path: save as `inputs/brief.md` (copy files, never move the user's originals).
   - None: draft one together in five short questions (problem; who it is for; must-have scope; constraints;
     how success is measured). Save as `inputs/brief.md` with a first line saying it was drafted with AI from the
     user's answers. Show the draft and let them correct it before going on.
3b. **Deliverables and constraints.** Read the brief, and any task description the user pasted, for what must be
   delivered and what is ruled out: formats, page limits, links that must appear and where, a video or demo,
   deadlines, required or forbidden tools, any rule about the design system, and any accessibility standard or law
   named (for example WCAG 2.2, ADA). Show what you found as a short
   list with the line it comes from, and ask the user to confirm or correct it. Save the confirmed list as
   `inputs/deliverables.md`. Never add a requirement the user did not confirm. If nothing is stated, use the
   defaults (engineering notes as PDF, one page, prototype link first).
4. **Research.** Ask what they have (multi-select): interview or support notes, survey export, analytics,
   app reviews, none. Ask for paths and copy them into `inputs/`.
   - None: say plainly what that means: synthesis rests on assumptions and is marked so, and the synthetic user
     test is switched off because personas cannot be grounded. Suggest the `lite` profile.
   - No quantitative data: S1 will be switched off in step 8.
5. **Confidentiality.** Ask if any of it is client or personal material. If yes: run `tl-init` now if needed, run
   `tl-scan-names`, show the candidates as a multi-select, write the ticked ones to `.private/redact-terms.txt`,
   and say which service will receive the redacted material (this session's model provider only).
6. **Depth and output language.** Ask the profile, one line each, naming the stages it runs:
   `lite` (S0, S1, S2, S5, S6, S7, S10), `standard` (adds S3, S4, S9, S11), `full` (adds S8 synthetic pre-test).
   Say that time and token figures appear on the status page once stages have run; never quote invented numbers.
   Time is active time: breaks of over 30 minutes (a night, a pause between days) are left out, so the work can
   be spread over several sittings. Optional: `tl-clock in` / `tl-clock out` when they sit down and stop also
   counts reading time the logs cannot see.
   Then ask the language for the outputs (default: the brief's language).
6b. **Your baseline (before any AI output exists).** If S11 is on, ask how they would do this work without AI:
   rough hours per phase (Understand, Shape, Build and check, Hand off) and what they would normally cut for lack
   of time (for example fewer directions, no edge-case catalogue, no review). Explain why now: asked after the
   AI results, the estimate would be biased. Write their words to `inputs/baseline.md` from
   `.throughline/templates/baseline.md`. If they skip it, say that S11 will have no comparison.
   Never give example numbers or a sample answer with numbers (hours, counts): any number you show anchors their
   estimate. Describe the format in words only (for example "hours per phase, or don't know").
6c. **Brand.** Ask whether the product has a brand: *existing* (ask for the guidelines; copy them into
   `inputs/brand/`, confidential like the other inputs), *host* (it lives inside another product's brand, for
   example a feature in an existing app), *new* (a new product without one: adds name candidates, logo concepts,
   tone of voice and a positioning draft to S4b, before the copy is written; `.throughline/templates/brand.md`),
   or *decide later* (asked again before S5). Recommend from the brief and quote the line. For *new*, also ask
   the depth: *core* (positioning from the benchmark, name candidates, logo concepts, tone of voice, colour and
   type: enough to design in its own voice and look) or *bvi* (a full brand visual identity on top: logo system,
   icon language and starter set, art direction, graphic elements, applications, a guidelines document and an
   asset pack). Cost: *core* adds brand work and choices to the S4b gate; *bvi* adds a second S4b pass and gate.
   `tl-config set brand.source <value>`, `brand.depth`, `brand.guidelines`.
7. **Design system and workbench.** First say in two lines why it matters: the prototype is built on one design
   system so every screen is consistent and engineers can map it to real components. Then ask, with
   AskUserQuestion, giving each option its process and its cost in one line (never invent time or token numbers):
   - **A public design system** (Material 3, Apple HIG-style, Fluent, another: name it). *Process:* no extra
     stage; the prototype uses the system's official components. *Cost:* lowest; fastest to a prototype.
   - **Our team's own design system.** *Process:* ask where it lives: a Figma library (needs the Figma connection
     in this session), a code package, or token/style files to copy into `inputs/design-system/`. Before S7 the
     main session turns a Figma library into a token file there (stage agents cannot use connectors). Treat it as
     confidential like the other inputs. *Cost:* little extra; fidelity depends on what is shared (a code package
     gives the real components, tokens alone give the look but components are rebuilt).
   - **A new visual language for this product.** *Process:* adds stage S4b after the direction is chosen: the AI
     proposes 2–3 visual languages as token sets with a sample screen each, contrast checked by a script, and you
     pick one at an extra gate. *Cost:* the highest of the three: one more stage on Fable 5.2, the most expensive
     model in the method, one more decision for you, and a slower S7 because components are styled from the
     tokens instead of taken ready-made. Real tokens and cost show in `logs/RUNS.md` after the run.
   - **Decide later.** Asked again at the S7 pre-flight gate; choosing a new language then adds S4b before S7.
   Recommend one with a reason (for a timed exercise or a first prototype, usually a public system).
   If `inputs/deliverables.md` or the brief limits the design system (for example "use a public design system"),
   offer only the options it allows and quote the line that rules the others out.
   Then ask where design work should happen, offering only what is really available: check which design tools
   are connected in this session (for example Figma tools) and list them as options, plus "code in this session
   only" and "decide later". If they want a tool that is not connected, say how to connect it (the app's
   connector settings or `/mcp`) and continue with "decide later". Stack and hosting are not asked here; they
   are proposed at the S7 pre-flight gate.
8. **Set up.** Run `tl-init` (if not yet), then `tl-config set` for: `project.id`, `project.title`,
   `project.description` (if given),
   `language.conversation` (the code from step 0), `language.artifacts`, `profile` (this also switches the
   stages), `design_system.source` (public, team, new or decide-later; `new` switches S4b on),
   `design_system.name`, `design_system.location`, `workbench.design_tool`, `handoff.format`,
   `handoff.page_budget`, `handoff.links_first` (from step 3b), and `stages.S1-data-prep off` / `stages.S8-synthetic-test off` where step 4
   requires it. Log one `data-governance` decision (inputs and redaction) and one `process` decision (profile,
   languages, design system) with `tl-log-decision`.
9. **Recap and go.** Show: what we are designing, which stages will run (with the gates where they decide),
   where the files are, and the path to `STATUS.html` with a suggestion to keep it open beside the chat.
   Ask "Start S0 (intake)?" On yes, go to `next`.

**After every stage and every gate**, end your message with one line: where the project is
(stage x of n), what is waiting for the user, and that STATUS.html is updated.

## `help`
Explain in the user's language, in under 15 lines: what Throughline is, the stage list with the gate at each, the
commands (`/throughline start | status | next | gate <stage> | bake-off`), where decisions are logged, and that
synthetic user results are hypotheses to test with real users.

## `status`
Run `tl-log-run --backfill` (recovers runs and activity the hooks missed), then `tl-status`. It prints each stage with its state, artifacts and the pending gate, and rewrites
`STATUS.html`. Show the text as is and give the path to the status page. When asked how long the work has taken,
run `tl-time` and show its table; never compute time from the first and last timestamps.
When the user says they are starting or stopping for the day and the manual clock is in use (`logs/clock.jsonl`
exists), run `tl-clock in` or `tl-clock out`.

## `next` / `run <stage>`
1. Check that every input the stage needs is `approved`. If not, say which gate is pending and stop.
   Before S3 and before S7, run the matching **pre-flight gate** below if its `workbench` values are still
   `decide-later`.
2. Invoke the stage skill with its plugin prefix (`throughline:intake`, `throughline:data-prep`,
   `throughline:synthesize`, `throughline:explore`, `throughline:select`, `throughline:visual-language` (S4b, only
   when `design_system.source` is `new`), `throughline:spec`, `throughline:copy`,
   `throughline:prototype`, `throughline:build-personas`, `throughline:synthetic-test`, `throughline:review`,
   `throughline:handoff`, `throughline:retro`). Each runs in its own subagent (`throughline:tl-*`).
3. If `method.config.yaml` has a model override for the stage, spawn the stage agent through the Agent tool with
   that model alias instead, and record a `model-routing` decision.
   Never do a stage's work in the main session. After the skill returns, run `tl-log-run --backfill` and
   `tl-status`: if the stage shows "No agent run logged", it ran without its subagent (wrong model, no time or
   token record, usually an outdated plugin version loaded in this session; the version is in the STATUS footer).
   Say so, ask the user to update the plugin and open a new session, and re-run the stage there.
4. For S8 runs, launch one `synthetic-test` per persona × run in parallel, then the `throughline:tl-aggregator` agent.
5. Run `tl-gate-review <stage>` and relay the brief it prints (headline, decisions, glance, watch-outs), with the
   path to `<stage-dir>/review.html`. Do not paste file contents. Then go to the gate.

## Pre-flight gates (the user decides the tools before the work starts)

**Before S3: exploration medium.** Ask how the directions should be explored: text concepts only (cheapest),
quick code sketches in this session (one rough screen per direction), or frames in a connected design tool
(Figma / Claude Design, only if connected). Recommend one with a reason tied to the profile and the time
budget. `tl-config set workbench.explore_in <value>`; log a `process` decision. Frames made in Figma follow
`.throughline/templates/figma.md` from the start.

**Before S5: brand, if still open.** If `brand.source` is `decide-later`, ask the onboarding brand question now;
choosing `new` runs S4b (brand first) before S5, so the voice is settled before S6 writes copy.

**Before S7: prototype toolchain.** If `design_system.source` is still `decide-later`, ask the step 7 question
first (choosing `new` now means S4b runs before S7). If it is `team` and lives in a connected Figma library, read
its variables and styles from the main session and write `inputs/design-system/tokens.json`, then
`tl-config set design_system.tokens inputs/design-system/tokens.json`. Then propose, in one short table, with a
reason per row:
- *Design system*: the chosen one and its source (public, team, new), and the token file if there is one.
- *Stack*: the lightest setup that runs the design system faithfully.
  *Public*: prefer the system's official implementation; state plainly if a library only approximates it (for
  example a component library that follows an older version of the system) and what that means for consistency.
  *Team*: the team's own package if it can be installed here; otherwise their tokens on unstyled accessible
  components, and say that the components are rebuilt, not theirs.
  *New*: the S4b tokens as CSS variables on unstyled accessible components.
- *Structure*: single-page app with a state switcher so every ST- state is reachable.
- *Where design lives*: code only, or also pushed to the connected design tool after S7. For Figma, say that
  the work follows `.throughline/templates/figma.md` from the first frame (components with variants, auto layout,
  variables bound to the tokens, frames named by ST- id).
- *Preview link*: a static host that gives a public link (for example Vercel, Netlify or GitHub Pages), and that
  the link is checked in a private browser window. Never publish without the user's explicit yes.
Ask the user to accept, change or replace each row. Write the result with `tl-config set workbench.stack ...`,
`workbench.design_tool ...`, `workbench.hosting ...` and log one `process` decision titled "Prototype toolchain",
with `ai_overridden` when they changed the proposal.

**After S7, if `workbench.design_tool` is a connected tool:** push the key screens (one per main state) to it from
the main session (stage subagents do not have connector tools), following `.throughline/templates/figma.md`, and record the file link in
`07-prototype/trace.json` under `design_file`.

**Publishing the preview (only on the user's explicit yes).** Run the deploy command S7 prepared, then ask the
user to open the link in a private browser window (it must open without a login) and record it in
`07-prototype/trace.json` under `preview_url`. The link exposes the prototype to anyone who has it: say so, and
check that no raw research, names or internal data are in the build.

**Before S10: output package.** Ask at the end, not at onboarding: needs change on the way. Show what
`inputs/deliverables.md` requires, then ask (AskUserQuestion, several choices allowed) what else they want to
take away; the required items stay in:
- *Engineering notes* (the default handoff document, in `handoff.format`).
- *Presentation* of the work. If chosen, ask which sections from `.throughline/templates/deck.md` (several),
  who it is for, the format (PPTX, PDF, Google Slides, HTML) and how many slides or minutes; never suggest a
  number. Visual style: the project's design system or visual language, or neutral.
- *Service blueprint*, from `.throughline/templates/service-blueprint.md`. Recommend it only when the service
  involves more than the screen (several actors, channels or back-office steps in the flows or research) and say
  which; otherwise list it without a recommendation.
- *Brand guidelines*, only when S4b made a full identity (`brand.depth: bvi`): `bvi.html` exported to PDF with
  the asset pack zipped beside it.
- *Figma handoff package*, only when `workbench.design_tool` is `figma`: from `.throughline/templates/figma.md`.
- Anything else they name (Other): say whether the approved artifacts can support it before agreeing.
Say which extras are outside the required deliverables, so they decide whether to submit them. Save the answers
as `inputs/package.md` and `tl-config set handoff.package ...`; log a `scope` decision. After S10, export each
item from the main session: the notes to `handoff.format`, the deck to its format with an available document
skill or converter (say so if none is), the blueprint HTML to PDF or PNG if asked, and the Figma work through the
connector following `templates/figma.md`. Nothing is sent or shared without the user's yes.

**Before S11: walkthrough video.** Ask whether the user wants a walkthrough video prepared (screens to show and
what to say). If no, S11 writes the outline only. If yes, ask in turn:
- *Length*: if `inputs/deliverables.md` states one, show it with its line and ask to confirm; otherwise ask in
  plain words how long they want it. Never suggest a length (it anchors them).
- *Language* of the video: the deliverables' language if stated, else ask.
- *Audience*: who will watch it (for example a hiring reviewer, the client, the team).
- *Their style*: ask for a sample of how they speak or write (a past script, a transcript, a few paragraphs of a
  talk), optional. Without one, S11 works from their own words on disk and says so.
- *What to leave out*: anything they do not want said or shown (for example figures they will not quote).
Save the answers as `inputs/video.md` (the sample word for word, with where it came from), then run S11 through the
Agent tool with model `sonnet` instead of its default (writing in someone's voice needs it) and log a
`model-routing` decision. If the S10 notes need the video link, run S11 before the S10 gate and keep the link
`[LINK NEEDED]` until the user has recorded it.

**After the S10 gate.** Export `10-handoff/engineering-notes.md` to `handoff.format` in the main session with a
document skill or converter that is available (say so if none is, and hand over the Markdown). Check the page
count against `handoff.page_budget`. Remind the user to open every link in a private window before submitting.

## `gate <stage>`
1. Run `tl-log-run --backfill`, then make sure `<stage-dir>/review.html` is current: run `tl-gate-review <stage>`. If the stage has no
   `review.json` (run before 0.8.0), write it in the main session from the stage's artifacts following
   `templates/review.schema.md`, then run the script. In the chat show only the brief the script prints and the
   path to the page: the page is where the user reads, scans the visuals and opens the detail. It stays local (it
   holds client material) and is never published. Offer to go deeper on any point.
   **Iterate before approving.** When the user gives input instead of a decision, re-run the stage (or edit the
   artifact) with that input, write the next version, fill `changes` in `review.json`, rebuild the page and ask
   again. Log what the input changed as a decision.
2. Ask the human the gate question from the stage skill, using AskUserQuestion, with the AI recommendation as the
   first option labelled "(Recommended)". The human may override.
3. For each decision, run `tl-log-decision` with: type, title, options, chosen, rationale (the human's words),
   evidence, `proposed_by` (ai:<model>, or human when the human brought the option), `decided_by` human,
   `--ai-recommended` (what the AI recommended, word for word) and `--ai-overridden` only when the human chose
   something other than that recommendation. A human-proposed option is never an override.
4. If the human found an AI output wrong or unsuitable, also log it with `--type ai-error` and the four `ai_error`
   fields (what was wrong, how detected, fix, prevention).
5. Mark approved artifacts with `tl-approve <path> --by human`. Never approve on the human's behalf.
   At the S10 gate, ask for every `[LINK NEEDED: ...]` (for example the video, recorded after the notes are
   drafted) and fill it in first: `tl-approve` refuses a file that still has one.

## `bake-off <stage> <model-a> <model-b>`
Run the same stage with the same approved inputs twice, through the Agent tool with each model alias, writing to
`<stage-dir>/bakeoff/<model>/`. Then have the `throughline:tl-critic` agent score both blind (labels A/B, not model names) against the
stage's definition of done. Show quality vs tokens (from `logs/runs.jsonl`) and record the human's choice as a
`model-routing` decision.

## Rules
- Talk to the user in the language they write in (`language.conversation: auto`). Write every artifact in
  `language.artifacts`. Stage subagents get the artifact language in their instructions.
- Never suggest a figure the user is asked to estimate or decide (hours, counts, targets); it anchors them.
- One stage at a time unless the stages are independent.
- Max `review.max_auto_fix_loops` automatic fix loops; then stop for a human gate.
- Client material never leaves the tools approved in `PROJECT.md`.
