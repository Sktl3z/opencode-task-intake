# Changelog

## Unreleased

### Added

- `task-intake/` package directory so cloned repositories preserve the correct skill ID.
- `index.json` HTTP skill catalog for OpenCode.
- Dependency-free `scripts/validate_skill.py` package validator.
- GitHub Actions validation workflow.
- `CONTRIBUTING.md`, `SECURITY.md`, issue templates, and pull-request template.
- `.gitattributes` for consistent line endings.
- MIT license in both the repository root and standalone skill directory.
- README instructions for manual and HTTP catalog installation.

### Changed

- Moved `SKILL.md`, `references/`, and `templates/` under `task-intake/` for correct distribution layout.

## v1.0.0 — Initial public release

Initial public release of the Task Intake skill for OpenCode.

### Added

- Intake gate that clarifies deliverable, scope, risk, depth, and verification before execution.
- Quick, standard, and deep intake modes.
- Focused question-design rules and a fallback numbered-question template.
- Task-specific question bank for common software, research, writing, automation, browser, and infrastructure tasks.
- Model, agent, subagent, skill, and tool routing guidance.
- OpenCode session model and agent switching examples.
- Risk and approval matrix.
- Verification matrix with concrete evidence requirements.
- End-to-end intake playbooks.
- Multi-turn intake record and approval ledger.
- Setup-summary and final-delivery templates.
