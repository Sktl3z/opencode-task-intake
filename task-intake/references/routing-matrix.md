# Routing, risk, and verification matrix

Use this reference after intake answers are known. It helps choose the model tier, primary agent, subagents, tools, risk controls, and evidence.

## Routing signals

| Task shape | Primary agent | Subagent(s) | Skills/tools | Model tier | Verification |
| --- | --- | --- | --- | --- | --- |
| Simple script or single-file edit | `build` | None | Read/write/edit + shell | Free/standard or flash | Run script, syntax check, or test |
| Focused question about a few files | `build` or `plan` if read-only | None | Read/grep/glob | Standard | Cite exact files/lines |
| Broad codebase search | `plan`/`build` with read-only discipline | `explore` | Glob/grep/read | Standard | Return paths and conclusions |
| Bug with unknown location | `build` after discovery | `explore` for mapping | Reproduce, logs, grep, tests | Standard/pro for tricky bugs | Failing test/repro then passing result |
| Multi-file feature or refactor | `plan` first, then `build` | `explore`; `general` for independent units | Edit/test/build tools | Strong coding/reasoning | Tests, typecheck, build, diff review |
| Read-only architecture/plan | `plan` | `explore` as needed | Read/search/docs | Strong synthesis | Staged plan with risks and test points |
| Research across many sources | Current primary agent | `general` for parallel research | Web search/fetch, citations | Strong synthesis | Sources, confidence, contradictions |
| Prose/docs editing | `build` | None | `humanize`, read/edit | Standard | Read-back and requirement check |
| OpenCode skill/config/plugin work | `build` | None unless broad search | `skill-maker`, `opencode`, file/API tools | Standard | `/api/skill`, `/api/plugin`, config parse/read-back |
| Scheduled or event-driven automation | `build` | None | `automation` namespace | Standard | Confirm job/schedule and next run |
| Browser workflow | `build` | None | `browser` or `browse:browse` | Standard | Screenshot/snapshot/confirmation |
| Destructive or production operation | `plan` for safe plan, then `build` only after explicit approval | `explore` for impact analysis | Dry-run, backup, logs | Strong reasoning | Backup, dry-run, rollback, post-check |

Do not use a subagent for a task that is smaller than the cost of writing the delegation prompt.

## Model selection guidance

### Tier matching

- **Free/standard/flash**: small scripts, formatting, simple explanations, one-file edits, routine commands.
- **Mid-tier coding model**: most implementation, debugging, data processing, and documentation tasks.
- **Pro/high-reasoning model**: architecture, large refactors, subtle bugs, security review, complex migrations, or long parallel research.
- **Specialist models**: use only for their specialty; do not select healthcare/cyber/audio/deep-research variants for ordinary coding.
- **Reasoning variants**: use higher variants for hard reasoning, but expect more latency and possibly higher cost. Do not assume `max` is needed for simple work.

### Cost rules

- Use `tools.opencode.models` pricing when available.
- Missing pricing means cost is unknown, not free.
- Prefer the user's provider and standard offering unless they request another provider/tier.
- Do not start paid model usage without confirmation if the user has not already approved cost.
- Do not set a model on a subagent unless the user explicitly asks for a particular model or variant.

## Session switching

### Model

```http
POST /api/session/<sessionID>/model
Content-Type: application/json

{
  "model": {
    "id": "<model-id>",
    "providerID": "<provider-id>",
    "variant": "<variant>"
  }
}
```

Returns `204`. Verify with `GET /api/session/<sessionID>`.

### Agent

```http
POST /api/session/<sessionID>/agent
Content-Type: application/json

{ "agent": "<agent-id>" }
```

The agent ID must come from `GET /api/agent`; do not invent it. If the internal API does not expose the route, ask the user to switch in the client.

## Delegation prompt structure

When using `explore` or `general`, include all context the child session lacks:

```text
Goal:
<one concrete result>

Scope:
<directories/files/topics in scope>

Out of scope:
<what not to change or investigate>

Permissions:
<read-only, or allowed edits/commands>

Context:
<error text, versions, constraints, prior findings>

Return:
<exact format: paths, summary, diff, risks, commands>

Verification:
<what evidence to include>
```

For `explore`, emphasize read-only search and absolute file paths. For `general`, split work into independent units and ask for sources, commands, and uncertainty.

## Risk and approval matrix

| Risk | Examples | Required handling |
| --- | --- | --- |
| Low | Read files, search code, query APIs, fetch public docs | Proceed after setup confirmation |
| Medium | Create/edit local files, run tests, install local dependencies, call non-destructive APIs | State actions; proceed if setup was confirmed |
| High | Delete/overwrite files, force git operations, push, open PRs/issues, publish, send messages, purchase, use credentials, change firewall/service config, restart services, create schedules | Explicit action-level approval; show target/command; prefer dry-run/backup |
| Critical | Production data deletion, security/credential changes, irreversible migrations, public announcements, spending beyond known cost | Stop, explain impact, require explicit confirmation and rollback plan |

Approval for one action does not authorize unrelated risky actions.

## Verification matrix

- **Python/Node/script**: run with normal and edge-case input; use `--help`, syntax check, lint, typecheck, or tests when available.
- **Bug fix**: reproduce before and after when possible; include exact command and output.
- **Web scraper/API client**: run against a safe test endpoint/page; show status code and parsed result.
- **Config change**: read the file back, validate JSON/JSONC structure, and query the relevant API.
- **Skill change**: query `/api/skill`, confirm exact ID/path/content markers, and check referenced files exist.
- **Plugin change**: query `/api/plugin` and inspect state/status; read logs if listed but inactive.
- **Automation**: confirm created job/schedule and explain trigger/time zone.
- **Browser**: provide screenshot, snapshot, final URL, or visible confirmation.
- **Research**: provide citations or source names, dates, and confidence.
- **No automated check exists**: say so and perform a manual/dry-run check; do not claim tests passed.

## Final response checklist

- [ ] The chosen model was inspected and its fit/cost explained.
- [ ] Agent/subagent/skill/tool choices match the task.
- [ ] Scope and risky actions were confirmed.
- [ ] The work was executed within the approved scope.
- [ ] Verification evidence is included.
- [ ] Changed files, commands, warnings, and next steps are clear.
- [ ] Secrets and unnecessary personal data are redacted.
