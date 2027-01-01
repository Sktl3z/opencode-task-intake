# Intake question bank

Use this file when choosing questions for a task. Do not ask every question. Select only the ones whose answers change the deliverable, routing, risk, or verification.

## Question design

Prefer questions like:

- “What should I produce: a plan, working code, a review, or an explanation?”
- “Should this stay read-only, or may I edit files and run commands?”
- “Do you want the fastest useful result or a thoroughly tested implementation?”
- “Which part is in scope, and what must remain unchanged?”
- “What would count as done?”

Avoid:

- Asking for a path or fact that can be discovered with read-only tools.
- Asking the user to choose a model/agent without explaining the tradeoff.
- Asking broad questions such as “What do you want?” when the request already names the task.
- Adding an “Other” option manually; the question tool adds custom answers automatically.

## Universal five

1. **Deliverable**: answer, explanation, plan, code, edit, review, test, automation, research, or artifact?
2. **Scope**: files, directories, repositories, accounts, APIs, platforms, or time range?
3. **Permission/risk**: read-only, local edits, installs, network calls, external actions, deletion, payment, scheduling?
4. **Depth/verification**: quick, standard, deep; what tests or evidence are expected?
5. **Context/constraints**: errors, URLs, versions, audience, style, deadlines, compatibility, or existing patterns.

## Task-specific banks

### Coding or scripting

- What should the program do, in one or two sentences?
- Inputs: files, API data, user input, clipboard, database, or command-line arguments?
- Outputs: terminal text, file, CSV/JSON, web page, API response, chart, or notification?
- Language/runtime: use the detected stack, or a specific language/version?
- Dependencies: standard library only, or are packages allowed?
- Should I create a file, and if so where?
- Should I run/test it with sample input?
- Error handling: fail fast, retry, log, or continue with partial results?
- Platform: Windows, macOS, Linux, browser, mobile, or server?

### Debugging

- What did you expect to happen versus what happened?
- Exact error message, stack trace, status code, and reproduction steps?
- When did it start, and what changed recently?
- Environment: OS, runtime, package versions, browser, device, or server?
- Is this production, staging, local, or a sample project?
- May I run the failing command/test and inspect logs?
- Should I fix the root cause, apply a temporary workaround, or only diagnose?
- Any data or secrets in logs that must be redacted?

### Refactor or code review

- Goal: readability, performance, maintainability, security, testability, or migration?
- Scope: one function, module, feature, service, or whole repository?
- Must public APIs, data formats, URLs, or database schemas remain compatible?
- Are tests present and allowed to run?
- Should I preserve behavior exactly, or may behavior change intentionally?
- Do you want a plan first, direct edits, or a written review only?
- Any coding conventions or architecture rules to follow?

### Research or web task

- What decision will the research support?
- Sources: official docs only, current web, academic, GitHub, pricing pages, or internal files?
- How current must the information be?
- Output: short answer, comparison table, report, recommendation, or citations?
- Should I verify conflicting claims with primary sources?
- Any budget or provider constraints for paid search/model use?

### Writing, editing, or documentation

- Audience and desired tone?
- Format: chat answer, README, docs page, email, release note, blog post, or commit message?
- Should I preserve the writer's voice, quotes, facts, and structure?
- Length target or must-cover points?
- Should I edit files directly or return text in chat?
- Any terminology, brand, or style guide?

### OpenCode configuration, skills, plugins, or MCP

- Global (`~/.config/opencode`) or project (`.opencode`) scope?
- Which OpenCode feature: model, agent, skill, plugin, MCP server, permission, automation, or service?
- May I edit config and install packages?
- Should existing entries, comments, and unrelated settings be preserved?
- Is a restart allowed, or should live reload be used?
- What API, log, or command output should verify success?

### Data analysis or automation

- Where is the data and what format is it?
- What question should the analysis answer?
- Should outputs be saved, and where?
- Are missing values, duplicates, time zones, or units important?
- Should the job run once, on a schedule, or in response to an event?
- What happens on failure: alert, retry, skip, or stop?
- May the automation send notifications or call external services?

### Browser or UI workflow

- Which site/app and what is the desired outcome?
- Is login, 2FA, payment, or account data involved?
- Should I use the in-app browser or the user's real browser?
- May I click/submit forms, or only read?
- What evidence proves completion: screenshot, confirmation text, URL, or saved data?
- Should the browser tab stay open afterward?

### Server, service, or infrastructure

- Is this local development, a shared server, production, or a VPS?
- May I restart services, change firewall/network settings, or install system packages?
- Is there a backup or rollback path?
- What is the maintenance window or downtime tolerance?
- Which logs and metrics can be inspected?
- Should changes be documented for repeatability?

## Example question sets

### “Write me a Python scraper”

1. What page/data should it scrape?
2. Should it print results, save JSON/CSV, or store them in a database?
3. Standard library only, or may I use `requests`/BeautifulSoup?
4. Where should the file live, and should I run it against a test page?
5. How should failures, rate limits, and missing fields be handled?

### “Fix this failing test”

1. May I run the test and inspect the relevant code?
2. Should I fix only the root cause, or also improve coverage?
3. Are dependency installs or network access allowed?
4. Should I preserve the current public API?
5. What verification command should pass before I finish?

### “Create a skill”

1. What recurring workflow should the skill handle?
2. Global or project scope?
3. Should it include templates/scripts/references, or one concise `SKILL.md`?
4. What tools, permissions, or side effects should it control?
5. How will we verify that OpenCode discovers it?
