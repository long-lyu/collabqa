# Detailed Workflow / 详细工作流程

## Phase 0 — Form the Team / 组建小组

1. Identify which layers the task touches: UI, frontend, backend, database, server/external system, product rules.
2. Select the minimum sufficient roles per `roles-and-teams.md`, including an AC and a CO (CO may be doubled).
3. Fill `assets/session-board-template.md` with: task id, scenario under test, role roster, who is CO, discussion notes, review assignments.
4. The CO decomposes the work into subtasks (`T-*`) with owners and deadlines on the coordinator task board, then announces the acceptance scope: what is in scope, what is explicitly out of scope.
5. Throughout all phases, the CO chases unanswered messages and overdue subtasks (`Q-*`) and handles blockers (`E-*`); each phase gate is not signed until the CO confirms its subtasks are closed.

**Output**: a completed session board with a populated task board.
**输出**: 填写完成的讨论看板（含任务看板）。

## Phase 1 — Analyze Scenarios / 场景分析

Use `scenario-analysis.md` as the pattern reference and fill `assets/scenario-worksheet.md`.

For each scenario record / 每个场景记录：

| Field | Description |
|-------|-------------|
| ID | `S01`, `S02`, ... stable within the task |
| Type | main / exception / boundary |
| Title | one-line business description |
| Preconditions | data state, permissions, environment |
| Browser actions | numbered clicks/typing/confirmations |
| Expected frontend | what the user should see |
| Expected backend/database | rows, fields, status values |
| Expected server/external | system state, files, processes |
| Cleanup | how to revert test data |

Never write a scenario as a bare name. A scenario without expected results is not testable.
**禁止只写场景名称** — 没有预期结果的场景不可测试。

## Phase 2 — Define Plan & Acceptance Criteria / 定方案与验收标准

1. Convert each scenario's expected results into measurable criteria in `assets/acceptance-sheet.md`.
2. Write criteria as assertions that can be marked pass/fail, e.g. "exactly one row where name=X", not "data looks right".
3. Assign a reviewer role to each criterion from the layer it belongs to.
4. Hold a short review: PM checks business rules, BE/DBA check data shape, SA checks system impact, AC checks testability.

**Gate**: criteria are specific, reviewed, and no criterion says "correct" without a measurable definition.

## Phase 3 — Execute in the Browser / 浏览器逐步操作

### Execution rules / 执行规则

1. Use a real browser automation tool — `scripts/browser_probe.py` (see `references/browser-automation.md`) or equivalent. Open the actual URL, log in as a real user, follow the real UI path. An HTTP GET of the data source is **not** a valid substitute: it cannot prove a click fired, an input was captured, or a validation ran.
2. Execute one scenario at a time in its own isolated run. Do not chain scenarios in a single session unless the scenario itself is about multi-step flow.
3. After each meaningful action, capture a screenshot and log the observed result. Capture console/page errors too — a silent JS exception is the usual cause of "the button did nothing".
4. If frontend blocks you (dialog not appearing, button disabled), stop and log it; do not bypass via API.
5. Clean up test data at the end of each scenario, or mark it as retained with a reason.

### Handoff to roles / 向角色移交（交互环入口）

Do not finish Phase 3 and then "go cross-check" later. After **each** browser action, open a message round immediately (see `references/interaction-protocol.md` and `assets/interaction-log-template.md`):

1. Decide the required checker roles from the action type (trigger matrix in `interaction-protocol.md`). A state change requires BE + DBA + SA; a data write requires DBA; a system side effect requires SA; a visual change requires UI + FE.
2. Write one Handoff `H-*` to those roles: what you just did, what to check, where to look, and the expected criterion id.
3. Wait for each Report `R-*` (raw observation + evidence path + match/mismatch). Send Clarify `C-*` if any is unclear.
4. The AC writes Verdict `V-*`. A fail creates an issue and a fix→re-run loop; a pass advances to the next action.

Append every message to `evidence/<task-id>/interaction-log.md`. This is the collaboration record that Phase 4 consumes and Phase 6 archives.

不要"先做完 Phase 3 事后再核对"。**每个**浏览器动作后立即开启一轮消息（见 `references/interaction-protocol.md` 与 `assets/interaction-log-template.md`）：按动作类型确定核验角色 → 写 Handoff → 收集 Report（必要时追问）→ AC 写 Verdict → 通过则进入下一步，失败则开问题并重跑。所有消息追加到交互日志，作为 Phase 4 的输入与 Phase 6 的归档产物。

### Evidence naming / 证据命名

```
evidence/<task-id>/S01_step01_dashboard.png
evidence/<task-id>/S01_step02_form_filled.png
evidence/<task-id>/S01_step03_confirm_dialog.png
evidence/<task-id>/S01_result.png
evidence/<task-id>/S01_db_query.txt
evidence/<task-id>/S01_server_check.txt
```

Rules / 规则：
- `<task-id>` = `YYYYMMDD-<short-name>` (e.g. `20261207-<your-feature>`).
- Prefix every file with its scenario ID so evidence maps to criteria.
- Keep raw output (do not paste only a summary) for database and server checks.

## Phase 4 — Three-Party Verification / 三方核对

Phase 4 aggregates the Phase 3.5 Reports into a per-criterion decision. The interaction log is the source of truth for backend/database/server observations; a `verify_triad.py` run adds one more read-only Report but never replaces a role's Report. 
Phase 4 把 Phase 3.5 的 Report 汇总为逐条标准的判定。交互日志是后端/数据库/服务器观察的事实来源；`verify_triad.py` 只增加一条只读 Report，不替代角色反馈。

### Layer 1 — Frontend / 前端

- One entity yields one card/row; no duplicate records from a supplementary action.
- Fields shown match what was submitted; source labels are real (not placeholders pretending to be servers).
- Occupied/conflict states render as designed; "suspected" states warn but do not block.
- Dialogs, toasts, and confirmations appear in the right order.

### Layer 2 — Backend / Database / 后端与数据库

- Row count and field values match the criteria sheet.
- Identity keys are canonical (one primary key form); no stale duplicate rows.
- Audit/operation logs contain the action without sensitive data (e.g. plaintext passwords).
- Provision/dispatch logs record per-target outcomes.

### Layer 3 — Server / External System / 服务器与外部系统

- Entity exists or does not exist as expected (use the appropriate read-only identity command for the platform).
- Attributes (identifier, location, permissions, description) match the platform record.
- Side effects are confined to the intended entity; system/service entities are untouched.
- Metadata-only files contain only metadata, never system-change commands.

### Using verify_triad.py / 使用核验脚本

`scripts/verify_triad.py` is a generic, read-only runner. Supply a JSON config describing three groups of checks; the script executes them and prints a pass/fail table.

```bash
python scripts/verify_triad.py --config evidence/<task-id>/triad-config.json
```

Config shape / 配置结构：

```json
{
  "task_id": "20261207-<your-feature>",
  "frontend": [
    {"name": "result count", "type": "http", "url": "<your GET endpoint>", "expect": {"path": "$.length", "op": "eq", "value": 1}}
  ],
  "database": [
    {"name": "record row", "type": "sql", "sql": "<your SELECT statement>", "expect": {"rows": 1}}
  ],
  "server": [
    {"name": "entity state", "type": "command", "command": "<your read-only check>", "expect": {"exit_code": 0}}
  ]
}
```

The script never writes to any system. Treat its output as evidence, not as a substitute for browser observation or for role Reports.
**脚本永不写任何系统。** 其输出作为证据，不替代浏览器观察，也不替代角色的 Report。

### Interaction round record / 交互轮记录

For full message formats, trigger matrix, and worked rounds, see `references/interaction-protocol.md`. Copy `assets/interaction-log-template.md` into `evidence/<task-id>/interaction-log.md` and append one Handoff→Report(s)→Verdict block per browser action. A Verdict without all required Reports is invalid; a re-run appends a new block and never overwrites the old one.

When a Verdict is `fail`, the verifier must append a **DEFECT** message (`D-*`) to the owner role (chosen by root-cause layer, not by who drove the browser), with symptom, violated criterion, evidence, reproduction, affected scope, and severity. The owner appends a **FIX-REPORT** (`FR-*`) with root cause, fix, and scenarios to re-run. Only then is a new Handoff→Report→Verdict round started; the issue closes when that re-run passes. A `fail` without a DEFECT message is an incomplete iteration.
完整消息格式、触发矩阵与示例见 `references/interaction-protocol.md`。Verdict 为 `fail` 时，验证角色必须向责任角色（按根因层选，而非按谁操作浏览器）追加 **DEFECT** 消息，含现象、违反的标准、证据、复现、影响范围与级别；责任人追加 **FIX-REPORT**（根因+修复+需重跑场景），之后才开启新一轮 Handoff→Report→Verdict；重跑通过才关闭问题。没有 DEFECT 消息的 fail 属于未完成迭代。

## Phase 5 — Issue Logging & Iteration / 问题记录与迭代

1. Record every failed criterion in `assets/issue-log-template.md`.
2. Classify severity: P0 (data loss/system break), P1 (core flow blocked), P2 (partial defect), P3 (cosmetic).
3. Record root cause, owner role, fix, and the exact scenarios re-run to verify.
4. After a fix, re-run the failed scenario **and all scenarios sharing the same code path** — not just the one that failed.
5. Append an iteration entry; never delete or overwrite the previous record.

## Phase 6 — Full Regression & Sign-off / 全场景回归与签收

1. Re-run every scenario from Phase 1 in a clean state.
2. Confirm all P0/P1 issues are closed; any waiver must be written and approved by PM and AC.
3. Fill `assets/final-report-template.md` following `final-gate.md`.
4. Collect sign-off from participating roles with names and timestamps.
5. Archive the whole `evidence/<task-id>/` directory as the immutable acceptance record.

## Useful habits / 实用习惯

- Prefer a fresh browser tab per scenario to avoid stale state.
- Clear search fields before typing; residual text is a common false-failure source.
- When a UI click seems to do nothing, inspect the DOM position before retrying — overlays often intercept clicks.
- When a backend change is made, restart the service and verify the new code is loaded before browser acceptance.
- Use query parameters to bust static asset caches when front-end scripts change.
