# Usability heuristics

S9 reviews every prototype against Jakob Nielsen's ten usability heuristics (Nielsen Norman Group, 1994, wording
updated 2020). Each has an id, HE-1 to HE-10, used in findings and in the coverage table. S5, S6 and S7 design
with all ten in mind and each ends with a design check (`templates/accessibility.md`), so S9 catches what slipped
through instead of finding the work missing.

| Id | Heuristic | What to look at in the prototype |
|---|---|---|
| HE-1 | Visibility of system status | Loading, saving, live and stale data each have a visible state; the user knows what just happened after every action; time-sensitive information shows how fresh it is |
| HE-2 | Match between system and the real world | Words, units, times and order of steps are the user's, as heard in the research, not internal or system terms |
| HE-3 | User control and freedom | Every state has a way back or out; a choice can be undone or changed; nothing irreversible happens without a clear step |
| HE-4 | Consistency and standards | The same thing has the same name, look and place on every screen; platform conventions for navigation, controls and gestures are kept |
| HE-5 | Error prevention | Risky or costly actions are confirmed or reversible; inputs constrain what can go wrong; defaults are safe |
| HE-6 | Recognition rather than recall | Options, earlier choices and the information needed to decide are on screen, not something the user must remember from another screen |
| HE-7 | Flexibility and efficiency of use | Frequent tasks take few steps; shortcuts, saved items or defaults speed up repeat use without getting in a first-time user's way |
| HE-8 | Aesthetic and minimalist design | Each screen shows what that decision needs and no more; the main action and the main fact stand out |
| HE-9 | Help users recognize, diagnose, and recover from errors | Every error and failure state says in plain words what happened, why when known, and what to do next, with the action to do it |
| HE-10 | Help and documentation | Terms, rules or numbers a user may not know are explained where they appear; help is short, findable and tied to the task |

## Coverage table

`09-review/findings.md` has a section with this table, one row per heuristic, all ten rows always present:

| Id | Heuristic | Checked | Findings | Looked at (when no finding) |
|---|---|---|---|---|
| HE-1 | Visibility of system status | yes | F-3, F-7 | |
| HE-7 | Flexibility and efficiency of use | yes | none | ST-1, ST-9, ST-21: repeat trip from saved list takes one tap |

- **Checked** is `yes` only when the states were actually reviewed against that heuristic.
- **Findings** lists the F- ids that cite this heuristic, or `none`.
- When there is no finding, **Looked at** names the ST- ids reviewed and what was seen there. "No issue" without
  where you looked does not count as checked.
- Each finding names its heuristic ids in its criterion line, for example `Criterion: R-4; HE-1, HE-9`.

Run `tl-heuristic-check 09-review/findings.md` before your report. It fails when a row is missing, unchecked,
without evidence, or when a finding cites a heuristic that its row does not list.
