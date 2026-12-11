<!-- Every stage output starts with this block. Fill every field; unknowns are written as [NEEDS CLARIFICATION (users|stakeholders|team): ...]. -->
---
stage: S2-synthesis            # stage id from docs/architecture.md §2
artifact: insights             # artifact name
version: 1                     # increments on every regeneration; never overwrite, write vN+1
status: draft                  # draft | in-review | approved | superseded
method_version: 0.1.0
inputs:                        # path@version of every approved input used
  - 01-data/stats.md@v1
produced_by:
  skill: synthesize@0.1.0
  agent: tl-synthesis
  model: claude-sonnet-5-5
  effort: high
approved_by: null              # set only at a human gate: "human:<initials>@<date>"
decisions: []                  # D- ids this artifact depends on or created
trace_ids: []                  # I-/R-/ST-/C-/EC-/F- ids defined in this artifact
open_questions: []             # every [NEEDS CLARIFICATION (who): ...] repeated here, with its who tag
---
