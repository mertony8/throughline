# Skill evals (planned)

Each stage skill gets a small eval set before it leaves `status: skeleton`:

- `evals/<skill>/cases.json`: input fixture (synthetic, never client data) + rubric items from the skill's
  definition of done.
- Run the skill and a no-skill baseline on the same fixture; a different-model grader scores both blind.
- A skill change is merged only if it does not regress its cases; the result is logged as a `skill-change` decision.

Borrowed from BMAD-METHOD (per-skill cases), pm-skills (no-skill baseline) and Anthropic's skill-creator (grader /
comparator).
