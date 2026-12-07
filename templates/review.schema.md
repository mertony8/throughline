# Review page data: `<stage-folder>/review.json`

Every stage agent writes `review.json` last. `tl-gate-review <stage>` turns it into `<stage-folder>/review.html`:
the human reads the top in under a minute, decides, and opens the folded sections only when something raises a
question. Write it in `language.conversation` from `method.config.yaml` (`language.artifacts` when it is `auto`).
Text fields accept `**bold**` and `` `code` ``: bold the few words that carry the point, nothing more.

## Top of the page (always visible, about 150 words in all)

```json
{
  "stage": "S2",
  "covers": "02-synthesis/insights.md@v2",
  "headline": "One sentence: what this stage established, with the key point in **bold**.",
  "decide": [
    {"question": "Bring live crowding into scope?",
     "options": [{"label": "In", "note": "adds one state"}, {"label": "Out"}, {"label": "Later", "note": "after launch data"}],
     "recommend": "Later", "why": "One source, and the data feed is unknown.", "stakes": "In would add a dependency on a feed we have not seen."}
  ],
  "glance": [{"label": "Insights", "value": "9", "note": "4 strong", "source": "02-synthesis/insights.md"}],
  "watch": [{"level": "high", "text": "R-4 has **no research evidence**.", "source": "02-synthesis/requirements.yaml#R-4"}],
  "changes": ["Since v1: I-3 merged into I-1 after your note at the gate."]
}
```

- `decide`: 1–3 items, the gate question(s) only. Omit for a stage without a gate.
- `glance`: up to 4 tiles. `value` must appear in `source` (the page marks a tile it cannot find there).
- `watch`: up to 3, only what could change a decision. `level`: `high`, `medium` or `low`.
- `changes`: only when this run revises an earlier version after human input.

## Detail (folded): `"sections": [{"title": "...", "open": false, "blocks": [...]}]`

| type | fields | use for |
|---|---|---|
| `cards` | `items: [{id, title, text, tag, sources: []}]`, optional `group_by: "tag"` | insights, states, findings, scope candidates, edge cases |
| `bars` | `items: [{label, value, n}]`, `unit` (default `%`), `source` | distributions, scores, time per stage |
| `compare` | `items: [{name, tag, summary, pros: [], cons: [], score}]` | directions (S3, S4), visual languages (S4b) |
| `flow` | `steps: [{label, note}]` | a user flow (S5) |
| `table` | `columns: []`, `rows: [[]]`, `source` | anything tabular that is not a distribution |
| `callout` | `tone` (`info`, `warn`, `good`), `text` | one point that must not be missed |
| `matrix` | `auto: "requirements"` | S2 requirement to insight trace, built by the script |
| `text` | `md` | short prose when nothing else fits |

Tags with built-in colours: `strong` `moderate` `weak`, `high` `medium` `low`, `in` `out` `later`, `pass` `fail`,
`new` `changed`. Colour is never the only signal: the tag text is always shown.

Rules: nothing in the review that the stage's artifacts do not say; every number carries its source; no new
analysis. The full documents are appended by the script, folded, so do not copy them in.
