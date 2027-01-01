# Security policy

## Supported versions

Security fixes are provided for:

- The latest release.
- The current `main` branch.

Older releases may not receive backported fixes.

## Reporting a vulnerability

Do **not** open a public GitHub issue for security vulnerabilities.

Use GitHub's private vulnerability reporting:

<https://github.com/Sktl3z/opencode-task-intake/security/advisories/new>

Include:

- A description of the issue and its impact.
- Steps to reproduce.
- The affected version or commit.
- Any suggested fix or mitigation.
- Logs or proof-of-concept details with secrets, tokens, and personal data redacted.

You should receive an initial response as soon as practical. Please give the maintainer reasonable time to investigate and release a fix before public disclosure.

## Scope

This repository contains Markdown instructions, templates, and a small validation script. Security concerns include, for example:

- Instructions that could cause unsafe command execution.
- Accidental inclusion of secrets or private data.
- A malicious or unsafe template/script.
- Distribution metadata that points users to an unintended source.

OpenCode itself, third-party model providers, GitHub, and external websites are outside this repository's control.
