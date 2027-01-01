# Intake playbooks

Use these end-to-end examples after choosing questions. Each playbook shows the minimum useful intake, recommended routing, approval boundary, and verification. Adapt to the live agents, models, skills, and tools; the API and current workspace always override the generic example.

## 1. Small script, API client, or scraper

**Signals:** “write me a Python script”, “call this API”, “scrape this page”, “automate this small task”.

**Ask only what changes implementation:**

1. What exact input, URL, API endpoint, or data should it use?
2. What output is wanted: terminal text, JSON/CSV file, database, chart, or notification?
3. Where should the file live, and may I create it?
4. Are third-party packages allowed, or standard library only?
5. May I run the script against a safe sample?

**Recommended setup:**

- Primary agent: `build`.
- Subagent: none for one small script; `explore` only if the script must fit an unfamiliar repository.
- Model: free/standard or mid-tier coding model; premium reasoning is usually unnecessary.
- Tools: write/edit, shell, web fetch/search if API docs are needed.
- Skills: none unless the task is OpenCode-specific.

**Approval:** package installs, network calls to private APIs, file writes outside the approved folder, and scheduled execution.

**Verification:** syntax check or actual run with a safe sample; show status code, output sample, generated file, or error handling.

**Watch for:** asking the user for a language/runtime already specified; scraping a page that requires login or payment without approval; hard-coding secrets.

## 2. Bug fix or failing test

**Signals:** error message, stack trace, failing test, unexpected behavior, “why doesn’t this work”.

**Ask:**

1. What was expected versus what happened?
2. Exact error, reproduction steps, environment, and recent changes?
3. May I run the failing test/command and inspect logs?
4. Should I diagnose only, apply a workaround, or fix the root cause?
5. Must public APIs, data formats, or existing behavior remain compatible?

**Recommended setup:**

- If the fault location is unknown: `explore` for read-only mapping, then `build`.
- If the location is known: `build` directly.
- Model: mid-tier coding model; stronger reasoning for subtle concurrency, data, or architecture bugs.
- Tools: grep/glob/read, shell tests, logs, edit.

**Approval:** dependency changes, production access, data mutation, restarts, or deleting code/data.

**Verification:** reproduce the failure first when practical, apply the smallest fix, then show the failing command now passing plus any regression checks.

**Watch for:** fixing symptoms without root cause, sharing unredacted logs, or claiming tests passed when they were not run.

## 3. OpenCode skill, config, plugin, or MCP change

**Signals:** “add a skill”, “update opencode.json”, “install a plugin”, “add an MCP server”, “change model/agent settings”.

**Ask:**

1. Global (`~/.config/opencode`) or project (`.opencode`) scope?
2. What behavior should the skill/config/plugin provide?
3. May I install packages or edit config?
4. Should existing entries, comments, and unrelated settings be preserved?
5. Is a restart explicitly requested, or should live reload be used?

**Recommended setup:**

- Primary agent: `build`.
- Skills: `skill-maker` for skills; `opencode` for config, plugins, MCP, service, and API details.
- Subagent: `explore` only for broad discovery across many config/project files.
- Verification tools: file read-back plus `/api/skill`, `/api/plugin`, `/api/agent`, or `/api/session` as relevant.

**Approval:** package/plugin installation, config edits, credentials, service restart, or changing global defaults.

**Verification:** exact ID/path, API record, content markers, JSON/JSONC validity, and preserved unrelated entries.

**Watch for:** re-serializing JSONC and destroying comments, restarting unnecessarily, inventing API fields, or removing entries the user did not name.

## 4. Research or comparison

**Signals:** “research”, “compare”, “what’s the best”, “find current information”, “summarize sources”.

**Ask:**

1. What decision will the research support?
2. Which sources are allowed: official docs, web, GitHub, pricing pages, papers, internal files?
3. How current must the information be?
4. Output: short recommendation, comparison table, report, or cited summary?
5. Any budget or provider constraints for paid search/model use?

**Recommended setup:**

- Primary agent: current primary agent, usually `build` for a written answer.
- Subagent: `general` for broad parallel research; `explore` for local files only.
- Tools: web search/fetch, read for local sources.
- Model: strong synthesis/reasoning for conflicting or technical sources.

**Approval:** paid search/model usage, accessing private sources, or writing a report file.

**Verification:** citations or source names/dates, explicit confidence, contradictions, and no invented facts.

**Watch for:** treating search snippets as full truth, using outdated docs, or presenting inference as a cited fact.

## 5. Writing, docs, or prose editing

**Signals:** README, email, release notes, blog post, documentation, “make this sound better”.

**Ask:**

1. Audience and desired tone?
2. Return text in chat or edit a file?
3. Length, format, and must-cover points?
4. Preserve the writer’s voice, quotations, facts, and structure?
5. Any style guide or terminology?

**Recommended setup:**

- Primary agent: `build`.
- Skill: `humanize` when the task is removing AI tone or making prose natural.
- Subagent: none unless research is also required.
- Tools: read/edit/write.

**Verification:** read the final text against the original facts, quotations, numbers, and requested format; read back edited files.

**Watch for:** changing claims, citations, names, dates, or direct quotes while rewriting style.

## 6. Destructive, production, or infrastructure operation

**Signals:** delete, overwrite, migrate, deploy, push, publish, restart, firewall, production database, credentials.

**Ask:**

1. Exact target environment and resource?
2. What is the intended irreversible effect?
3. Is there a backup, snapshot, rollback, or dry run?
4. What is the maintenance window or downtime tolerance?
5. Who must approve, and what evidence confirms approval?

**Recommended setup:**

- Start with `plan` or read-only `build` analysis.
- Use `explore` for impact mapping across files/services.
- Model: stronger reasoning for migration/rollback planning.
- Do not execute until action-level approval is explicit.

**Approval:** show the exact command/target, affected scope, backup/rollback plan, and expected impact.

**Verification:** dry run, backup confirmation, post-check, logs/metrics, and rollback readiness.

**Watch for:** broad commands such as recursive delete without a precise target, force push, production restarts, or treating earlier setup approval as approval for a new destructive action.

## 7. Scheduled or event-driven automation

**Signals:** “run every day”, “remind me”, “when this event happens”, “monitor”, “notify me”.

**Ask:**

1. Trigger: schedule, cron, one-time reminder, or external event?
2. Time zone and exact time/frequency?
3. What action should run, and what should the notification contain?
4. What happens on failure?
5. Are credentials, external APIs, or message sending involved?

**Recommended setup:**

- Primary agent: `build`.
- Tools: the `automation` namespace discovered through the tool catalog; do not invent scheduler APIs.
- Verification: confirm the created job/schedule, next run, prompt/action, and delivery channel.

**Approval:** external messages, paid API calls, credential use, or jobs that modify files/services.

**Watch for:** ambiguous time zones, duplicate schedules, and automations that retry dangerous actions.
