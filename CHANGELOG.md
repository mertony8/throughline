# Changelog

All notable changes to Throughline. Versions follow SemVer. Skill changes also get a `skill-change` decision in
`decisions/method-decisions.jsonl`.

## [0.2.1] - 2026-12-06
### Fixed
- Stage skills now fork into `throughline:tl-*` agents: plugin agents are namespaced by Claude Code, so the
  unprefixed names in 0.2.0 would not resolve. Orchestrator invokes stage skills with the `throughline:` prefix.
- Docs: the orchestrator command is `/throughline:throughline`.

## [0.2.0] - 2026-12-06
### Added
- Guided onboarding: `/throughline` (or `/throughline start`) asks what you are designing, takes or drafts a brief,
  collects research, sets confidentiality, depth, output language and design system, then sets the project up.
- `/throughline help`.
- `tl-config` (read/set one config value) and `tl-scan-names` (redaction candidates for a human to confirm).
- Language settings: conversation follows the user; artifacts use `language.artifacts`.
- Portable commands: `tl-init` copies them into `.throughline/bin`, so stages also work outside Claude Code.
- MIT licence. Synthetic test fixture `evals/fixtures/mini-library`. Smoke-test guide `docs/testing.md`.
- Method decisions D-008 (licence) and D-009 (Claude Code first, separate repo).

## [0.1.0] - 2026-12-06
### Added
- Architecture draft, benchmark and synthetic-user research (`docs/`).
- 14 stage subagents with explicit model and effort (`agents/`).
- 13 stage skills (skeletons, forked into their stage agents) and the `throughline` orchestrator skill.
- Templates: artifact frontmatter, PROJECT.md, decision schema, persona card, edge lenses.
- Commands: tl-init, tl-redact, tl-log-decision, tl-approve, tl-status, tl-trace-check, tl-render-logs,
  tl-check-public, tl-log-run (PostToolUse hook).
- Method decision log D-001…D-007.
