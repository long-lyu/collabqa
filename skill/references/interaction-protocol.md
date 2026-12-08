# Role Interaction Protocol / 角色交互协议

## Purpose / 目的

Roles in a real team do not work in isolation: the person driving the browser must **tell** other roles what to inspect, those roles **report back** with evidence, and the group **judges** the result together — then repeats, step by step. This document defines that message flow so collaboration becomes an explicit, auditable exchange instead of a static list of names.

真实团队里的角色不是各干各的：操作浏览器的人必须**告诉**其他角色去查什么，那些角色带着证据**反馈**回来，小组再共同**判定**结果——如此一步步循环。本文定义这套消息流，让协作成为显式、可审计的"对话"，而不是一份静态的花名册。

> This is the execution kernel that connects Phase 3 (browser execution), Phase 4 (cross-check), and Phase 5 (iteration). Read it before executing any step.
> 这是连接 Phase 3（浏览器执行）、Phase 4（多方核对）、Phase 5（迭代）的执行内核。执行任何一步前先读它。

---

## Core Idea / 核心思想

Every meaningful browser action triggers **one round of structured messages** among roles. A round has three message types, and may include clarification exchanges:

每一次有意义的浏览器动作都会触发角色之间**一轮结构化消息**。一轮包含三种消息类型，并可包含追问：

```
  [Browser action] 浏览器动作
        │
        ▼
  ┌─────────────────────────────────────────────┐
  │  1. HANDOFF   (driver → checker roles)       │
  │     "我刚做了 X，请你去查 Y，期望看到 Z"      │
  └─────────────────────────────────────────────┘
        │
        ▼
  ┌─────────────────────────────────────────────┐
  │  2. REPORT    (checker roles → driver/AC)    │
  │     "我查到的是 A，证据在 ...，符合/不符合"   │
  └─────────────────────────────────────────────┘
        │  (optional) ⇅ CLARIFY 追问与补充
        ▼
  ┌─────────────────────────────────────────────┐
  │  3. VERDICT   (AC, with driver)              │
  │     "三方一致 → 本步通过 / 不一致 → 开问题"   │
  └─────────────────────────────────────────────┘
        │
        ├── pass  → next step / scenario
        └── fail  → DEFECT (AC/QA → owner role) → FIX-REPORT (owner → AC/QA)
                    → re-run this step (append a new round) → new Verdict
```

When a Verdict is `fail`, the verdict alone does not fix anything. The AC (or QA) must send an explicit **DEFECT** message to the role that owns the fix. That owner investigates, fixes, and replies with a **FIX-REPORT**, which triggers a new verification round. This is the "failure → notify repair" loop, and it is a first-class part of the protocol (details in § Message Types → DEFECT / FIX-REPORT).
当 Verdict 为 `fail` 时，判定本身不会修复任何问题。验收（或测试）角色必须向负责修复的角色发出明确的 **DEFECT** 消息；责任人排查、修复后回 **FIX-REPORT**，触发新一轮核验。这就是"失败→通知修复"闭环，是协议的一等组成部分（见 § 消息类型 → DEFECT / FIX-REPORT）。

**Rule**: No step is "done" until its round reaches a Verdict. No Verdict is valid without a Report from every required checker role. A `fail` Verdict with no DEFECT message is an incomplete iteration.
**规则**：一轮消息未到达 Verdict，该步骤不算完成；缺少任一必需核验角色的 Report，Verdict 无效；存在 `fail` Verdict 却没有 DEFECT 消息，属于未完成的迭代。

**CO oversight / 主持人督办**: running alongside the round, the Coordinator issues `TASK` (decompose & dispatch), `CHASE` (poke unanswered messages/overdue subtasks), and accepts `ESCALATE` (blockers). The CO keeps the round moving but never decides pass/fail.
**主持人督办**：与交互轮并行，流程主持人发 `TASK`（分解下发）、`CHASE`（督办未回应消息/超时子任务）、接收 `ESCALATE`（阻塞）。CO 保证交互轮推进，但不做通过/失败判定。

---

## Message Types / 消息类型

### 1. HANDOFF (H) — 移交核验请求

Sent by the **driver** (the role operating the browser, usually QA) to one or more **checker roles** immediately after a browser action. It tells them exactly what to look at.

由**操作人**（驱动浏览器的角色，通常是 QA）在一次浏览器动作后，立即发给一个或多个**核验角色**。它明确告诉对方要查什么。

| Field / 字段 | Required | Description / 说明 |
|--------------|----------|--------------------|
| `id` | yes | `H-<scenario>-<step>-<n>` e.g. `H-S01-03-1` |
| `step` | yes | Scenario + step this belongs to / 所属场景与步骤 |
| `from` | yes | Sender role code / 发起角色代号 |
| `to` | yes | Recipient role code(s) / 接收角色代号（可多个） |
| `action` | yes | The browser action just performed (verbatim) / 刚执行的浏览器动作（原样） |
| `check` | yes | What the recipient must inspect / 要求对方核验的具体内容 |
| `where` | yes | Where to look: API endpoint / table+query / command+host / log / 去哪里查 |
| `expect` | yes | The specific expectation, referenced to a criterion ID / 具体期望，引用验收标准编号 |
| `evidence_to` | yes | Evidence file path to write / 证据写入路径 |
| `deadline` | no | When a reply is needed / 期望回复时机 |

**Example / 示例**（generic placeholders / 通用占位符）:

```yaml
id: H-S01-03-1
step: S01 / step 3 (submit main action)
from: QA
to: [BE, DBA]
action: clicked "<submit>" after filling "<form>"
check: confirm the action persisted exactly once and returned the expected status
where:
  - BE: "POST <endpoint> response body + application log"
  - DBA: "SELECT ... FROM <table> WHERE <key> = '<test-value>'"
expect: criterion C-02 (exactly one row; fields match submission)
evidence_to: evidence/<task-id>/S01_step03_be_response.txt, S01_step03_db.txt
```

### 2. REPORT (R) — 核验反馈

Sent by each **checker role** back to the driver and AC. It carries raw observations and evidence, not a bare "looks fine".

由每个**核验角色**发回给操作人和验收工程师。必须携带原始观察与证据，而不是一句"看起来没问题"。

| Field / 字段 | Required | Description / 说明 |
|--------------|----------|--------------------|
| `id` | yes | `R-<handoff-id>-<role>` e.g. `R-H-S01-03-1-DBA` |
| `handoff` | yes | The H id being answered / 所响应的 H 编号 |
| `from` | yes | Reporting role code / 反馈角色代号 |
| `observed` | yes | Raw observed result (verbatim output/count/state) / 原始观察结果 |
| `evidence` | yes | Path(s) to evidence file(s) / 证据文件路径 |
| `match` | yes | `match` / `mismatch` / `unclear` against the referenced criterion / 与标准的比对 |
| `criterion` | yes | Which criterion this addresses / 对应的验收标准编号 |
| `note` | no | Side effects, related scenarios, caveats / 副作用、关联场景、注意事项 |

**Example / 示例**:

```yaml
id: R-H-S01-03-1-DBA
handoff: H-S01-03-1
from: DBA
observed: "row count = 1; <key>=<test-value>; <field> matches submitted value"
evidence: evidence/<task-id>/S01_step03_db.txt
match: match
criterion: C-02
note: no stale duplicate rows found for <test-value>
```

### 3. CLARIFY (C) — 追问（optional / 可选）

When a Report is incomplete or ambiguous, the driver or AC sends a Clarify back to that role, which must answer with a new Report. Clarify is how "iterative conversation" happens inside a single step.

当某条 Report 不完整或有歧义时，操作人或 AC 向该角色发回追问，对方必须以新的 Report 回应。追问就是"单步内部迭代对话"的体现。

| Field / 字段 | Description / 说明 |
|--------------|--------------------|
| `id` | `C-<handoff-id>-<n>` e.g. `C-H-S01-03-1-1` |
| `to` | Role asked to clarify / 被追问的角色 |
| `question` | The specific gap / 具体缺失点 |
| `reply` | The answering Report id / 回应的 Report 编号 |

### 4. VERDICT (V) — 判定

Produced by the **Acceptance Engineer (AC)**, with the driver, after all required Reports (and any Clarify replies) are in. It is the pass/fail decision for one step.

由**验收工程师（AC）**与会同操作人，在所有必需 Report（及追问回应）到齐后产出。它是该步骤的通过/失败判定。

| Field / 字段 | Description / 说明 |
|--------------|--------------------|
| `id` | `V-<scenario>-<step>` e.g. `V-S01-03` |
| `step` | Scenario + step / 场景与步骤 |
| `reports` | List of Report ids considered / 纳入判定的 Report 编号列表 |
| `frontend` | Frontend observation summary (from driver) / 前端观察摘要 |
| `triad` | `FE:BE:DBA:SA` consistency — pass / fail per layer / 各层一致性判定 |
| `decision` | `pass` / `fail` |
| `reason` | Why, tied to criteria / 依据（关联验收标准） |
| `next` | `next-step` / `next-scenario` / `open-issue:<id>` / 下一步 |

### 5. DEFECT (D) — 失败通知修复请求

Sent by the **verifier** (AC, or QA when AC delegates) to the **owner role** immediately after a `fail` Verdict. It is the formal "hand off the failure for repair" message: the verifier does not fix it themselves, they notify the role whose scope the root cause belongs to, with everything that role needs to reproduce and fix.

由**验证角色**（AC，或 AC 委托的 QA）在 `fail` Verdict 后立即发给**责任角色**。这是正式的"把失败移交修复"消息：验证者不自己修，而是通知根因所属职责的角色，并附上对方复现与修复所需的一切信息。

| Field / 字段 | Required | Description / 说明 |
|--------------|----------|--------------------|
| `id` | yes | `D-<issue-id>-<n>` e.g. `D-I01-1` |
| `issue` | yes | Linked issue id in `assets/issue-log-template.md` / 关联问题编号 |
| `from` | yes | Verifier role code (AC / QA) / 验证角色代号 |
| `to` | yes | Owner role code (role whose scope owns the root cause) / 责任角色代号 |
| `verdict` | yes | The `V-*` that failed / 触发的失败 Verdict 编号 |
| `symptom` | yes | Observable wrong behavior, verbatim / 可观察的错误行为（原样） |
| `expected` | yes | Which criterion was violated / 违反了哪条验收标准 |
| `evidence` | yes | Paths: screenshot + Report(s) + raw output / 证据路径：截图+Report+原始输出 |
| `reproduce` | yes | Exact scenario/step + actions to reproduce / 可复现的场景/步骤与动作 |
| `scope` | yes | Other scenarios that may share the root cause (must re-run after fix) / 可能同根因、修复后必须重跑的其他场景 |
| `severity` | yes | P0/P1/P2/P3 (see issue-iteration.md) / 严重级别 |
| `expected_fix_by` | no | When the fix / FIX-REPORT is needed / 期望修复反馈时间 |

**Who to notify / 通知谁**：choose the owner by root-cause layer, not by who ran the browser — a wrong API contract → BE; a wrong/missing row → DBA; a real system state mismatch → SA; a rendering issue → FE/UI; a business-rule dispute → PM. When the root cause is not yet certain, send the DEFECT to the most likely owner and request a Clarify-style root-cause reply.
按**根因所属层**选责任人，而非按谁操作的浏览器——接口契约错误→BE；数据行错误/缺失→DBA；真实系统状态不符→SA；渲染问题→FE/UI；业务规则争议→PM。根因未明时，发给最可能的责任人并要求其以根因结论回应。

**Example / 示例**（generic placeholders / 通用占位符）:

```yaml
id: D-I01-1
issue: I-01
from: AC
to: BE
verdict: V-S01-03
symptom: "<submit> returned success but <field> in response differs from input"
expected: criterion C-02
evidence:
  - evidence/<task-id>/S01_step03_confirm_dialog.png
  - evidence/<task-id>/S01_step03_be_response.txt
  - R-H-S01-03-1-BE
reproduce: "S01 / step 3 — fill <form> with <value>, click <submit>"
scope: [S01, S04, S07]   # all scenarios sharing <endpoint>
severity: P1
expected_fix_by: before next regression round
```

### 6. FIX-REPORT (FR) — 修复反馈

Sent by the **owner role** back to the verifier (AC/QA) after implementing the fix. It closes the DEFECT loop and authorizes a new verification round. It states what changed and — critically — which scenarios the owner believes must be re-run, so the verifier can build the re-run Handoffs.

由**责任角色**在完成修复后发回验证角色（AC/QA）。它闭合 DEFECT 环，并授权开启新一轮核验。内容说明改了什么，且——关键地——责任人认为必须重跑哪些场景，供验证者据此构建重跑 Handoff。

| Field / 字段 | Required | Description / 说明 |
|--------------|----------|--------------------|
| `id` | yes | `FR-<issue-id>-<n>` e.g. `FR-I01-1` |
| `defect` | yes | The DEFECT id being answered / 所响应的 DEFECT 编号 |
| `from` | yes | Owner role code / 责任角色代号 |
| `root_cause` | yes | Confirmed cause (not a guess) / 确认的根因（非猜测） |
| `fix` | yes | What changed (files/modules, brief) / 改了什么（文件/模块，简述） |
| `restart_note` | no | Service restart / asset version bump done for the fix / 重启或资源版本更新情况 |
| `rerun_requested` | yes | Scenario/step ids the owner asks to re-verify / 请求重验的场景/步骤 |
| `evidence` | no | Commit/diff/log proving the fix / 证明修复的提交/diff/日志 |

**Example / 示例**:

```yaml
id: FR-I01-1
defect: D-I01-1
from: BE
root_cause: "<endpoint> trimmed <field> before persistence"
fix: "removed trim() in <module>, added unit guard"
restart_note: "backend restarted; /api/health ok"
rerun_requested: [S01/step3, S04, S07]
evidence: evidence/<task-id>/I01_fix_diff.txt
```

**Loop rule / 闭环规则**: `Verdict(fail)` → `DEFECT` → `FIX-REPORT` → new `Handoff` round → new `Verdict`. The issue is closed only when the re-run Verdict is `pass`. If the re-run still fails, append a new DEFECT (`D-I01-2`), never overwrite the first. 
**闭环规则**：`Verdict(fail)` → `DEFECT` → `FIX-REPORT` → 新 `Handoff` 轮 → 新 `Verdict`。只有重跑 Verdict 为 `pass` 时问题才关闭。若重跑仍失败，追加新 DEFECT（`D-I01-2`），不覆盖第一条。

### 7. TASK / CHASE / ESCALATE — 主持人推进消息

The **Coordinator (CO)** owns these three messages. They are what keep the process moving instead of stalling on an unanswered message. The CO facilitates; it never makes pass/fail judgments (AC owns those).
**流程主持人（CO）**负责这三种消息，正是它们让流程不因某条消息无人回应而停摆。CO 只推进，不做通过/失败判定（AC 负责）。

| Message | id | from → to | Purpose / 用途 | Key fields / 关键字段 |
|---------|----|-----------|----------------|----------------------|
| **TASK** | `T-<phase>-<n>` | CO → role(s) | Decompose a phase/scenario into subtasks and dispatch / 把阶段/场景分解为子任务并下发 | phase, subtask, owner role, deliverable, deadline, depends-on |
| **CHASE** | `Q-<round-or-task>-<n>` | CO → owner | Chase an open subtask/Handoff/DEFECT that has no reply / 督办未回应的子任务/Handoff/DEFECT | target id, elapsed, requested action, reply-by |
| **ESCALATE** | `E-<n>` | any role → CO | Report a blocker and request reassign/unblock / 报告阻塞并请求协调 | blocker, impact, needed decision, suggested owner |

**When CO acts / CO 何时介入**:
1. At the start of each phase — emit `TASK` to split it into subtasks with owners and deadlines (recorded in the session board's task list).
   每个阶段开始——发 `TASK` 拆成带责任人与时限的子任务（记入看板任务表）。
2. When a Handoff has no Report, a DEFECT has no FIX-REPORT, or a subtask is overdue — emit `CHASE` to the owner.
   当某 Handoff 无 Report、DEFECT 无 FIX-REPORT、子任务超时——向责任人发 `CHASE`。
3. When a role reports blocked (`ESCALATE`) — reassign, unblock, or escalate to PM/AC for a decision.
   当角色报告阻塞（`ESCALATE`）——重新分配、解除阻塞，或升级给 PM/AC 决策。
4. At each gate — confirm all subtasks for the phase are closed before the AC signs the gate.
   每个 gate 前——确认该阶段所有子任务已关闭，再由 AC 签收 gate。

**Example / 示例**（generic placeholders / 通用占位符）:

```yaml
id: T-P3-2
from: CO
to: [QA, DBA, SA]
phase: Phase 3.5 / S01
subtask: "Verify <entity> state across DB and server"
owner: {QA: drive browser, DBA: query <table>, SA: read-only check on <host>}
deliverable: "R-H-S01-01-1-DBA, R-H-S01-01-1-SA"
deadline: "same round"
depends-on: H-S01-01-1
```

CO messages are logged in the interaction log alongside Handoff/Report/Verdict, so the facilitation trail is auditable too.
CO 消息与 Handoff/Report/Verdict 一起记入交互日志，使推进过程同样可审计。

---

## Trigger Matrix / 触发矩阵

Which role must be told, and what to check, depends on the **kind of action**. Use this table to build Handoffs. It is generic — map concrete endpoints/queries/commands in the downstream feature-level skill.

要通知哪个角色、核验什么，取决于**动作类型**。用此表构建 Handoff。下表是通用的——具体的接口/查询/命令在下游功能级 skill 中映射。

| Action type / 动作类型 | Driver / 操作人 | Must notify / 必须通知 | What each checks / 各自核验 |
|-----------------------|-----------------|------------------------|------------------------------|
| Create / submit / 新建提交 | QA | BE, DBA | BE: response + business rule; DBA: row count + field values |
| State change (disable/enable/delete) / 状态变更 | QA | BE, DBA, SA (+ FE if UI state) | BE: API/status; DBA: persisted state; SA: real system state & side-effect scope |
| Dispatch / provision / 下发分发 | QA | BE, SA | BE: per-target dispatch log; SA: target system actually changed |
| Read / list / search / 查询展示 | QA | FE, BE | FE: rendered result vs input; BE: returned dataset |
| Validation / bad input / 校验与异常输入 | QA | FE, BE | FE: inline error/toast; BE: rejected with correct code |
| Identity / duplicate decision / 身份与重复判定 | QA | BE, DBA, PM | BE: matching rule; DBA: key canonicalization & duplicates; PM: business identity rule |
| Visual / layout / 视觉布局 | QA | UI, FE | UI: visual consistency; FE: no layout-driven behavior break |

**Rule**: If an action has a **system-level side effect**, SA is always a required checker. If it **persists data**, DBA is always required.
**规则**：动作若有**系统级副作用**，SA 必为核验角色；若**持久化数据**，DBA 必为核验角色。

---

## Round Lifecycle / 一轮消息的生命周期

1. **Driver acts** — QA performs one isolated browser action and captures a screenshot.
   操作人执行一个隔离的浏览器动作并截图。
2. **Driver hands off** — QA writes one Handoff per required checker role (or one Handoff with multiple `to`). Put it in the Interaction Log (see `assets/interaction-log-template.md`).
   操作人写 Handoff，记录到交互日志。
3. **Checkers report** — Each recipient runs only read-only checks and writes a Report with raw evidence.
   核验角色只做只读核验，写带原始证据的 Report。
4. **Clarify if needed** — If any Report is `unclear` or missing, AC/QA sends Clarify; recipient replies with a new Report. Repeat until clear.
   若 Report 为 unclear 或缺失，AC/QA 发追问，对方补 Report，直到清晰。
5. **AC verdicts** — AC writes the Verdict, tying each layer to a criterion.
   AC 写 Verdict，把每层关联到验收标准。
6. **Route** — `pass` → next step; `fail` → log an issue in `assets/issue-log-template.md` and start a fix→re-run loop (Phase 5). The re-run appends a **new round**; never overwrite the old one.
   分流：通过→下一步；失败→记录问题并进入修复重跑（Phase 5），重跑追加新一轮，不覆盖旧记录。

---

## Message Records / 消息记录

- All messages of a task are appended to **`evidence/<task-id>/interaction-log.md`**, created from `assets/interaction-log-template.md`.
  任务的所有消息追加到交互日志，由模板创建。
- Message ids are stable and sequential; never renumber past messages.
  消息编号稳定且递增；不得重排历史消息。
- Evidence files are named with the scenario/step and message id, per `workflow.md` evidence rules.
  证据文件按场景/步骤与消息编号命名，遵循 workflow 的证据规则。
- The Interaction Log is a first-class artifact: it is reviewed in Phase 6 and archived in the final report.
  交互日志是一等产物：Phase 6 评审并归档进最终报告。

---

## Relationship to Other Documents / 与其他文档的关系

- `workflow.md` — defines when rounds happen inside the six phases.
  workflow 定义六阶段中何时发生交互轮。
- `roles-and-teams.md` — defines who the roles are; this doc defines how they talk.
  roles-and-teams 定义角色是谁；本文定义角色如何对话。
- `acceptance-criteria.md` — provides the criterion ids referenced by `expect` / `criterion`.
  acceptance-criteria 提供被引用的标准编号。
- `issue-iteration.md` — handles the fail path after a Verdict.
  issue-iteration 处理 Verdict 失败后的分支。
- `assets/interaction-log-template.md` — the blank log to copy for each task.
  每个任务复制使用的空白日志模板。
