# CollabQA Quick Start / 快速上手

This walkthrough runs a complete CollabQA acceptance test from scratch.

## 0. Choose your entry point

- **WorkBuddy**: install `dist/collabqa-team.zip` (see main README, Option A).
- **Other agent**: copy `agent/AGENTS.md` into your project root.
- **Methodology only**: read `skill/SKILL.md`.

## 1. Prepare evidence directory

```bash
mkdir -p evidence/<task-id>/
cp skill/assets/scenario-worksheet.md evidence/<task-id>/
cp skill/assets/acceptance-sheet.md evidence/<task-id>/
cp skill/assets/interaction-log-template.md evidence/<task-id>/interaction-log.md
cp skill/assets/issue-log-template.md evidence/<task-id>/
```

## 2. Phase 0 — form the team

Minimum: CO (you) + AC + at least one role that matches the task.
Record the roster in `session-board-template.md`.
At least 2 roles, always AC and CO.

## 3. Phase 1–2 — scenarios and criteria (BEFORE any testing)

- Fill the scenario worksheet: **main / exception / boundary**.
- Write acceptance criteria per layer:
  - Frontend — what the user sees after the action (use a browser)
  - Backend/database — what row/API value should be
  - Server/system — what system state should be
- **If two layers use the same field name, confirm its meaning in both layers first.**
  (Otherwise you get false failures — e.g. a derived "active in last 30 days" field
  vs a stored "not disabled" field.)

## 4. Phase 3+3.5 — execute and interact

For each action:

1. QA drives the browser (real click/type/confirm) via `browser_probe.py`.
2. QA sends `HAND` to the checker roles required by the trigger matrix:

   | Action type | Required checkers |
   |-------------|-------------------|
   | State change | BE + DBA + SA |
   | Data write | DBA |
   | System side effect | SA |
   | Visual / interaction | UI + FE |
   | Identity / rule judgment | PM + BE + DBA |

3. Each checker returns `REPORT` with raw observation + evidence path + match.
4. AC issues `VERDICT` (pass/fail). CO chases missing reports.
5. Append the whole round to `interaction-log.md`. Never overwrite.

Example browser config (feature-agnostic placeholders):

```json
{
  "steps": [
    {"id": "S01_step01", "action": "goto", "url": "<url>"},
    {"id": "S01_step02", "action": "set_hash", "value": "<route>"},
    {"id": "S01_step03", "action": "wait", "selector": "<search-input>", "timeout": 8000},
    {"id": "S01_step04", "action": "fill", "selector": "<search-input>", "value": "<value>"},
    {"id": "S01_step05", "action": "assert_text", "selector": "<result-count>", "contains": "<expected>"},
    {"id": "S01_step06", "action": "dom_text", "selector": "<result-body>"},
    {"id": "S01_step07", "action": "screenshot", "name": "S01_result"}
  ]
}
```

## 5. Phase 5 — when a test fails

```
VERDICT(fail)
  → DEFECT (AC → owner by root-cause layer; include symptom/criterion/evidence/reproduce/scope/severity)
  → FIX-REPORT (owner: CONFIRMED root cause + fix + scenarios to re-run)
  → new verification round
  → VERDICT(pass) closes the issue
```

A guessed root cause is rejected. Re-runs append new rounds; old records stay.

## 6. Phase 6 — sign off

Re-run **all** scenarios (not only failed ones). No open P0/P1, evidence complete,
AC signs the final report. Copy `assets/final-report-template.md` into
`evidence/<task-id>/final-report.md`.

## Tips

- Frontend verification without a browser is not verification. GET is only a
  backend cross-check.
- "Clicked but nothing happened" is usually a silent JS error — always check
  console errors captured by the probe.
- If a criterion causes a false failure, fix the criterion (with PM confirming
  semantics), not the product.
