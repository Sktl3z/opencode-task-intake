# Task Intake for OpenCode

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

## Installation

### Global installation

Copy the `task-intake` directory into your OpenCode global skills directory:

```text
~/.config/opencode/skills/task-intake
```

On Windows:

```text
%USERPROFILE%\.config\opencode\skills\task-intake
```

The final path should contain `SKILL.md`:

```text
~/.config/opencode/skills/task-intake/SKILL.md
```

### Project installation

For a single project, copy it to:

```text
.opencode/skills/task-intake
```

OpenCode discovers skills automatically. A server restart is normally not required.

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

```text
task-intake/
├── SKILL.md
├── references/
│   ├── playbooks.md
│   ├── question-bank.md
│   └── routing-matrix.md
└── templates/
    ├── intake-record.md
    ├── question-prompt.md
    └── setup-summary.md
```

## How it works

The main `SKILL.md` contains the always-needed workflow. Detailed material is loaded only when relevant:

- `references/question-bank.md` — questions by task type.
- `references/routing-matrix.md` — model, agent, tool, risk, and verification routing.
- `references/playbooks.md` — complete examples from request to recommended setup.
- `templates/setup-summary.md` — setup and final-delivery format.
- `templates/question-prompt.md` — fallback question format.
- `templates/intake-record.md` — multi-turn facts, decisions, and approvals.

## Safety model

Task Intake is designed to prevent premature or unauthorized work:

- It does not produce the final answer or make changes before the intake gate is satisfied or explicitly skipped.
- Read-only inspection is allowed before questions when it avoids asking for discoverable facts.
- Risky actions require explicit approval.
- Approvals are scoped to the action and target.
- Secrets, tokens, passwords, and private URLs should be redacted from reports.

## Requirements

- OpenCode with skill discovery enabled.
- The structured `question` tool is recommended but not required; the skill includes a numbered fallback.
- Code Mode or authenticated OpenCode API access is needed only for automatic model/agent switching and live model/agent inspection.

## License

This project is licensed under the [MIT License](LICENSE).

Copyright (c) 2027 Bahaa Alkhateeb.
