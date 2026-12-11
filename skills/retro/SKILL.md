---
name: retro
description: "Throughline S11-retro: Compute time, tokens, cost and defects caught per stage and compare with a manual baseline."
context: fork
agent: throughline:tl-retro
background: false
metadata:
  version: 0.2.0
  stage: S11-retro
  status: skeleton   # refined just before its first real run; changes logged as skill-change decisions
---

# S11-retro: retro

You are running stage **S11-retro** of a Throughline project in the current working directory.

## Inputs
`logs/runs.jsonl`, `logs/decisions.jsonl`, `logs/activity.jsonl`, `logs/clock.jsonl` (if used), the human's manual baseline in `inputs/baseline.md` (written at
onboarding, before any AI output), the approved artifacts of the stages that ran.

## Steps
1. Run `tl-log-run --backfill` (adds any run the hook missed), then `tl-render-logs` and `tl-time` (writes `logs/TIME.md`; `tl-time --json` for the figures).
2. Table per stage: **active time** from `tl-time`, split into AI runs and human and main session; tokens by model,
   estimated cost, decisions, AI errors caught, loops, and S9 findings by the stage they escaped from. Never use the calendar span (first to last timestamp) as the
   time a stage took: it includes nights and breaks. Say how many breaks were left out and the threshold used.
3. Compare with the baseline: active time per phase against the baseline hours (the baseline is an estimate, the
   active time a measurement: say so), and what the workflow made possible that the baseline would cut
   (for example number of directions explored, edge cases catalogued, checks run). List what the logs cannot show, starting with the
   limits `tl-time` prints. If the manual clock was used, show both figures and the difference.
4. Write a walkthrough outline for a short video or review call (about 5 minutes), each item naming the file to
   show on screen: the problem and the deliverables; the workflow on `STATUS.html`; one gate where the human
   decided, preferably one where the AI proposal was overridden (D- id); one AI error caught and how it was found
   (from the `ai-error` decisions; if none was logged, say so and never invent one); model routing and cost
   (`logs/RUNS.md`); the prototype state by state; the comparison with the baseline and what stays human.

5. If `inputs/video.md` exists, turn the outline into `11-retro/video-script.md` for the length it gives:
   - **Before recording**: the tabs to open, in order, with their paths (a STATUS snapshot, `tl-status --as-of`, if
     `project.milestone` is set), and what to close or hide.
   - **Sections** with start and end times that add up to the length. Each has *On screen* (the file or URL and
     what to point at, scroll to or click) and *Say* (the spoken lines).
   - **Words fit the time**: about 130 to 150 spoken words per minute; give the word count per section and in total,
     and cut until it fits. Short sentences, one idea each, said the way a person talks, not read.
   - **Their voice**: write *Say* in the first person as the user speaks. Take vocabulary, sentence length, tone and
     habits from the style sample in `inputs/video.md`; without one, from their own words on disk (`inputs/baseline.md`,
     decision rationales the human gave, options the human proposed) and write
     `Style: from their own words on disk, no sample given` at the top. Never put in claims, feelings or opinions
     they did not express; where the script needs their view, write `[YOUR WORDS: what to say here]`.
   - **Every figure** is from `metrics.md` or the logs, with its source in a comment after the line; leave out
     anything `inputs/video.md` says to leave out. Show only redacted or approved material on screen, never raw
     inputs.
   - End with a short checklist: links to open in a private window, figures to check against the screen, total time.

## Outputs
`11-retro/metrics.md`, `11-retro/walkthrough-outline.md` and, when asked for, `11-retro/video-script.md`, each with the frontmatter from
`.throughline/templates/artifact-frontmatter.md` and `status: draft`.

## Definition of done
All figures from the logs; gaps listed; every walkthrough item points to a real file or log entry; a video script fits its length by word count and
has no claim the user did not make.

## Review page
In `review.json`, use: `bars` of active time per phase against the baseline hours (source `logs/TIME.md`); `table` of AI errors caught;
when there is a video script, a `flow` of its sections with their times and a glance tile with its length and word count; no gate.

## Human gate (handled by the main session, not by you)
None.
