# Task Intake for OpenCode

[![Validate skill](https://github.com/Sktl3z/opencode-task-intake/actions/workflows/validate.yml/badge.svg)](https://github.com/Sktl3z/opencode-task-intake/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![GitHub release](https://img.shields.io/github/v/release/Sktl3z/opencode-task-intake)](https://github.com/Sktl3z/opencode-task-intake/releases)

**Task Intake** is an [OpenCode](https://opencode.ai/) skill that clarifies a task before the agent answers, plans, edits, or runs risky commands. It asks only decision-changing questions, then recommends the model, agent, subagents, skills, tools, approval level, and verification steps.

## Why use it?

Agents often jump to a solution before knowing the deliverable, scope, risk tolerance, or verification criteria. Task Intake adds a lightweight front door:

1. Inspect read-only context first.
2. Ask focused questions.
3. Resolve missing or conflicting answers.
4. Choose the right model, agent, tools, and workflow.
5. Record approvals and assumptions.
6. Execute with checkpoints and evidence.
7. Re-run intake when scope or risk changes.

## Features

- Quick, standard, and deep intake modes.
- Focused question design with recommended defaults.
- Task-specific question banks for coding, debugging, research, writing, OpenCode configuration, automation, browser work, and infrastructure.
- Model and agent routing based on live OpenCode APIs.
- Optional session model/agent switching through the OpenCode session API.
- `build`, `plan`, `explore`, and `general` routing guidance.
- Risk and approval matrix for edits, installs, deletion, publishing, payments, credentials, restarts, and scheduling.
- Verification planning for code, config, skills, plugins, research, browser tasks, and automations.
- Multi-turn intake ledger and approval tracking.
- End-to-end playbooks for common task types.
- Fallback numbered questions when the structured question tool is unavailable.
- An `index.json` catalog for HTTP-based OpenCode skill installation.

## Installation

### Option 1: Copy the skill directory

Clone the repository:

```powershell
git clone https://github.com/Sktl3z/opencode-task-intake.git
```

Copy the `task-intake` folder into your global OpenCode skills directory:

```powershell
Copy-Item -Recurse `
  .\opencode-task-intake\task-intake `
  "$HOME\.config\opencode\skills\"
```

The final path must be:

```text
%USERPROFILE%\.config\opencode\skills\task-intake\SKILL.md
```

For a project-specific install, copy the folder to:

```text
<your-project>\.opencode\skills\task-intake\
```

### Option 2: Use the HTTP skill catalog

OpenCode can load skills from an HTTP catalog. Add this URL to the `skills` array in `~/.config/opencode/opencode.json` or `opencode.jsonc`:

```json
{
  "skills": [
    "https://raw.githubusercontent.com/Sktl3z/opencode-task-intake/main/"
  ]
}
```

The catalog is defined by [`index.json`](./index.json). OpenCode downloads the files listed for the `task-intake` skill.

OpenCode normally discovers new skills and config changes without a server restart.

## Usage

Mention the skill explicitly:

```text
@task-intake Refactor the notification system.
```

Or use the slash form if your OpenCode client supports it:

```text
/task-intake Write a Python API client.
```

You can also ask OpenCode to question you before starting:

```text
Ask me clarifying questions and choose the best agent and tools before writing code.
```

## Repository structure

The publishable OpenCode skill is the [`task-intake/`](./task-intake) directory:

```text
opencode-task-intake/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── workflows/validate.yml
├── scripts/
│   └── validate_skill.py
├── task-intake/
│   ├── SKILL.md
│   ├── LICENSE
│   ├── references/
│   │   ├── playbooks.md
│   │   ├── question-bank.md
│   │   └── routing-matrix.md
│   └── templates/
│       ├── intake-record.md
│       ├── question-prompt.md
│       └── setup-summary.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
└── index.json
```

## Validation

Run the dependency-free package validator:

```sh
python scripts/validate_skill.py
```

It checks frontmatter, catalog completeness, referenced files, licenses, and accidental machine-specific paths.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md). Security issues should be reported privately as described in [SECURITY.md](./SECURITY.md).

## License

This project is licensed under the [MIT License](./LICENSE).

Copyright (c) 2027 Bahaa Alkhateeb.
