# Changelog

All notable changes to Throughline. Versions follow SemVer. Skill changes also get a `skill-change` decision in
`decisions/method-decisions.jsonl`.

## [0.1.0] - 2026-12-06
### Added
- Architecture draft, benchmark and synthetic-user research (`docs/`).
- 14 stage subagents with explicit model and effort (`agents/`).
- 13 stage skills (skeletons, forked into their stage agents) and the `throughline` orchestrator skill.
- Templates: artifact frontmatter, PROJECT.md, decision schema, persona card, edge lenses.
- Commands: tl-init, tl-redact, tl-log-decision, tl-approve, tl-status, tl-trace-check, tl-render-logs,
  tl-check-public, tl-log-run (PostToolUse hook).
- Method decision log D-001…D-007.
