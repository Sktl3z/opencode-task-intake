# Contributing to Task Intake

Thanks for improving the Task Intake skill.

## Before changing the skill

1. Read `task-intake/SKILL.md` and the relevant file in `task-intake/references/` or `task-intake/templates/`.
2. Keep the skill focused on intake, routing, approvals, and verification. If a change introduces a separate workflow with different triggers, consider creating a separate skill.
3. Preserve the skill ID `task-intake` and the directory name `task-intake/`.
4. Do not add secrets, private URLs, tokens, or machine-specific usernames.
5. Prefer concrete steps, decision tables, examples, and verification commands over generic advice.

## Repository layout

The publishable skill lives in [`task-intake/`](./task-intake). Repository-level files such as `README.md`, `index.json`, `scripts/`, and `.github/` support distribution and maintenance.

## Local validation

Run the dependency-free validator:

```sh
python scripts/validate_skill.py
```

It checks:

- Required frontmatter fields.
- The `task-intake/SKILL.md` entry point.
- Files listed in `index.json`.
- That every skill file is included in the catalog.
- Relative references from `SKILL.md`.
- Presence of the license files.

## Testing in OpenCode

1. Copy or symlink `task-intake/` into `~/.config/opencode/skills/task-intake`.
2. Ask OpenCode to list skills or query `GET /api/skill`.
3. Invoke the skill with `@task-intake` and try a realistic request.
4. Confirm that it asks only decision-changing questions, recommends a setup, and verifies the result.

OpenCode normally reloads skill changes without a server restart.

## Pull requests

Please include:

- A short summary of the workflow change.
- Why the change improves routing, safety, or usability.
- Validation output.
- Any new references/templates and their purpose.

Keep pull requests focused. Large rewrites should be discussed in an issue first.
