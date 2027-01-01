# Intake and setup summary

Use this template after the user answers intake questions and before execution. Keep it compact; remove sections that do not apply.

## Intake

- **Task:** <one-sentence goal>
- **Deliverable:** <answer / plan / code / edit / review / research / automation / artifact>
- **Scope:** <files, directories, systems, APIs, or topics in scope>
- **Out of scope:** <important exclusions>
- **Risk level:** <low / medium / high / critical>
- **Depth:** <quick / standard / deep>
- **Constraints:** <versions, platform, compatibility, style, budget, deadline>
- **Assumptions:** <noncritical defaults if information was missing>
- **Working record:** For multi-turn or risky work, track facts, approvals, and execution state in `intake-record.md`.

## Recommended setup

- **Model:** `<providerID/modelID#variant>`
  - Why: <capability/cost/latency fit>
  - Cost: <known pricing or “unknown”>
  - Switch status: <already active / API switch succeeded / user must switch / proceed on current model>
- **Primary agent:** `<build | plan | custom-id>`
  - Why: <implementation vs read-only planning vs custom fit>
- **Subagent(s):** `<none | explore | general>`
  - Why: <direct work, broad search, parallel research, etc.>
- **Skills:** `<exact skill IDs or none>`
- **Tools:** `<read/grep/glob/edit/write/shell/web/browser/automation/API>`
- **Approach:**
  1. <first step>
  2. <second step>
  3. <verification and delivery>
- **Verification:** <tests, commands, API checks, file read-back, screenshots, citations>
- **Approval needed for:** <installs, edits, deletion, push/publish, payment, restart, schedule, external messages; or “none beyond local implementation”>

## Confirmation

Proceed with this setup?

- **Recommended:** Proceed as described.
- **Change setup:** Adjust model, agent, scope, depth, or permissions.
- **Plan only:** Do not make changes yet.

---

# Final delivery template

## Result

<What was accomplished, in the user's requested format.>

## Changed

- `<path or setting>` — <what changed>

## Verified

- `<command / API / test / read-back>` → <evidence>

## Warnings

- <None, or describe failures, missing tools, manual steps, or uncertainty>

## Next step

<Optional one clear next action.>
