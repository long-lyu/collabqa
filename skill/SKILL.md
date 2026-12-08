---
name: collabqa
description: Collaborative acceptance-testing methodology for website and platform development. This skill should be used when a team needs to test a feature or change through role-based collaboration: forming a discussion group, decomposing main/exception/boundary scenarios, defining the plan and acceptance criteria before execution, verifying step by step in a real browser, cross-checking frontend/backend/database/server results, logging issues and iterating, and running full-scenario regression before sign-off. Trigger phrases include "test with CollabQA flow", "run the acceptance workflow", "organize a multi-role test", "按 CollabQA 流程测试", "按验收流程测试", "组建角色小组验收". It is methodology-first and feature-agnostic; plug concrete product details into the bundled templates.
agent_created: true
---

# CollabQA — Collaborative Acceptance Testing Workflow

## Overview / 概述

CollabQA turns an ad-hoc test into a repeatable, auditable, multi-role acceptance process. It is **methodology-first and feature-agnostic**: it does not hard-code any product, page, or API. Every concrete task fills in the bundled worksheets and produces a self-contained test record under `evidence/<task-id>/`.

Collaboration is **message-driven**: each browser action triggers a role-to-role round — the driver sends a Handoff ("I did X, check Y, expect Z"), checkers return evidence-bearing Reports, and the AC issues a Verdict — so roles genuinely talk to each other instead of filling in a shared document in isolation.

CollabQA 把零散的测试变成可复用、可审计、多角色协同的验收流程。它是**方法论优先、不绑定具体功能**的：不写死任何产品、页面或接口。每次具体任务只需填写配套模板，并在 `evidence/<task-id>/` 下产出完整的测试记录。

协作是**消息驱动**的：每次浏览器动作触发一轮角色对话——操作人发出 Handoff（"我做了 X，请查 Y，期望 Z"），核验角色带证据返回 Report，验收工程师给出 Verdict——让角色真正互相对话，而不是各自孤立地填一份共享文档。

## When to Use / 触发条件

Use this skill when any of the following applies / 出现以下任一情况时触发：

- A feature, fix, or change needs end-to-end acceptance before release / 功能、修复或变更需要上线前端到端验收。
- A defect was reported and needs a reproducible, three-party verified regression / 缺陷需要可复现、三方核对的回归测试。
- A test must be executed by a browser as a real user and cross-checked against database and server state / 测试必须在浏览器真实操作，并与数据库、服务器状态交叉核对。
- Multiple roles (UI, frontend, backend, DBA, server, QA, PM, acceptance) must discuss and sign off / 需要多角色（UI、前端、后端、DBA、服务器、测试、产品、验收）讨论并签收。
- The team wants a reusable, open-source, versioned test methodology / 团队希望沉淀可复用、可开源、可持续迭代的测试方法论。

Do **not** use it for pure unit tests, static code review, or a single read-only query / 纯单元测试、静态代码审查或单次只读查询不使用本 skill。

## Core Principles / 核心原则

1. **Plan before execution** — No browser action until the scenario list, plan, and acceptance criteria are written down.
   **方案先行** — 未写清场景、方案与验收标准前，不做任何浏览器操作。
2. **Small isolated actions** — Verify one business action at a time; pass it before moving on.
   **小动作隔离** — 一次只验证一个业务动作，通过后再进入下一步。
3. **Real browser operation** — Drive the UI as a user (click, type, confirm) via browser automation; never substitute an API call or direct DB write for a user action. An HTTP GET cannot prove a click fired — see `references/browser-automation.md`.
   **浏览器真实操作** — 用浏览器自动化按用户路径点击/输入/确认，禁止用接口调用或直接写库代替用户动作。HTTP GET 无法证明点击真的发生——见 `references/browser-automation.md`。
4. **Three-party cross-check** — Frontend display, backend/database records, and server/external system state must all match.
   **三方核对** — 前端显示、后端/数据库记录、服务器/外部系统状态三者一致才算通过。
5. **Multi-role collaboration** — Form the smallest sufficient group; every role reviews and modifies artifacts within its own scope.
   **多角色协同** — 组建最小足够的小组；每个角色在自己职责范围内讨论、核对并修改产物。
5a. **Message-driven interaction** — Roles collaborate by exchanging explicit messages, not by working in isolation: after every browser action the driver sends a Handoff telling checkers what to inspect; checkers return Reports with evidence; the AC issues a Verdict. No step is complete without this round. See `references/interaction-protocol.md`.
   **消息驱动交互** — 角色通过显式消息协作，而非各自孤立工作：每次浏览器动作后，操作人发出 Handoff 告诉核验角色查什么；核验角色带证据返回 Report；验收工程师给出 Verdict。没有这一轮，步骤不算完成。见 `references/interaction-protocol.md`。
5b. **Facilitation by a Coordinator** — A designated CO keeps the process moving: it decomposes phases into subtasks, dispatches them (`TASK`), chases unanswered messages and overdue subtasks (`CHASE`), and accepts blocker reports (`ESCALATE`). The CO never makes pass/fail judgments — that belongs to the AC.
   **流程主持人督办** — 指定 CO 推动流程：把阶段拆成子任务并下发（`TASK`）、督办未回应消息与超时子任务（`CHASE`）、接收阻塞上报（`ESCALATE`）。CO 不做通过/失败判定——那是 AC 的职责。
6. **Strict identity rule** — When deciding whether two records are the same person/entity, require all agreed key fields to match; incomplete matches are "suspected", never auto-merged.
   **严格身份规则** — 判断两条记录是否同一人/同一实体时，约定的关键字段必须全部一致；信息不全只标记"疑似"，不得自动合并。
7. **Evidence by default** — Screenshots, logs, and command output are mandatory artifacts, not optional extras.
   **证据留证** — 截图、日志、命令输出是必需产物，不是可选项。
8. **Append-only iteration** — Add new scenarios and records; never silently overwrite history.
   **增量迭代** — 新场景与记录只追加，不静默覆盖历史。

## Workflow / 工作流程

The six phases below are sequential. Complete each phase's gate before starting the next. **Phase 3.5 is the interaction kernel** that runs between execution and cross-check: every browser action triggers a role-to-role message round. Detailed instructions live in `references/workflow.md` and `references/interaction-protocol.md`; load them when executing a phase.

### Phase 0 — Form the Team / 组建小组

1. Read `references/roles-and-teams.md` and `assets/team-roster.json`.
2. Map the task to the **minimum sufficient roles**. Not all roles are required; at least two must participate, one must act as Acceptance Engineer (AC), and one as Coordinator (CO) to drive the process (CO may be doubled by QA/AC in a small team).
3. Record the roster, each role's scope, who is CO, and the discussion mechanism in the session board (`assets/session-board-template.md`).

**Gate**: A written roster exists with named roles and scopes.

### Phase 1 — Analyze Scenarios / 场景分析

1. Read `references/scenario-analysis.md`; fill `assets/scenario-worksheet.md`.
2. Decompose into three buckets:
   - **Main scenarios** — the happy path (e.g. first-time create, normal submit).
   - **Exception scenarios** — failure cases (e.g. input failure, duplicate entry, permission denied, connection loss).
   - **Boundary scenarios** — edge cases (e.g. supplementary create for an existing entity, multiple entries at once, empty/overlong fields, concurrent writes).
3. For every scenario write: preconditions, browser actions, expected frontend/backend/server results, and cleanup.

**Gate**: Every scenario has a plan, not just a name.

### Phase 2 — Define Plan & Acceptance Criteria / 定方案与验收标准

1. Read `references/acceptance-criteria.md`; fill `assets/acceptance-sheet.md`.
2. For each scenario state measurable criteria per layer: frontend, backend/database, and server/external system.
3. Have the roles review the sheet: backend/DBA validate data expectations; server engineer validates system expectations; PM validates business expectations; acceptance engineer owns the final wording.

**Gate**: Criteria are specific enough to be checked as pass/fail, and are reviewed by the group.

### Phase 3 — Execute in the Browser / 浏览器逐步操作

1. Operate a real browser as a user: open the page, log in, fill forms, click confirm, observe toasts and dialogs. Use `scripts/browser_probe.py` (see `references/browser-automation.md`) so clicks/inputs are genuinely captured; an HTTP GET is **not** valid evidence for a frontend action.
2. Execute **one scenario at a time**. After each action, capture a screenshot into `evidence/<task-id>/` using the naming rule in `references/workflow.md`.
3. If a step cannot be completed, stop and log it in the issue log; do not "work around" it with an API call.
4. Capture console/page errors: a click that "did nothing" is often a silent JS failure that GET can never reveal.

**Gate**: Every planned action has an execution record and evidence.

### Phase 3.5 — Role Interaction Round / 角色交互轮（execution kernel / 执行内核）

> This is not a passive hand-off between phases; it is the live conversation that makes "collaboration" real. Read `references/interaction-protocol.md` before the first step.

For **every** browser action in Phase 3, immediately run one message round and append it to `evidence/<task-id>/interaction-log.md` (from `assets/interaction-log-template.md`):

1. **Handoff** — the driver sends `H-*` to each required checker role, stating what was just done, what to check, where to look (`where`), and the expected criterion (`expect`). Use the trigger matrix in `interaction-protocol.md` to decide who must be notified: a state change → BE + DBA + SA; a data write → DBA; a system side effect → SA; a visual change → UI + FE.
2. **Report** — each checker performs **read-only** checks and returns `R-*` with raw observations, an evidence path, and a match/mismatch verdict against the criterion.
3. **Clarify** — if any Report is `unclear` or missing, the driver/AC sends `C-*`; the checker replies with a new Report.
4. **Verdict** — the AC writes `V-*`, stating per-layer consistency (FE/BE/DBA/SA) and pass/fail, tied to criterion ids.

Only a `pass` Verdict allows moving to the next action. A `fail` Verdict must send a **DEFECT** message (`D-*`, verifier → owner role by root-cause layer) carrying symptom, violated criterion, evidence, reproduction steps, affected scope, and severity; the owner replies with a **FIX-REPORT** (`FR-*`, root cause + fix + scenarios to re-run). Then re-enter this same round with a **new appended round** (never an overwrite of the old one). See `references/interaction-protocol.md` § DEFECT / FIX-REPORT.

**Gate**: The interaction log has one complete Handoff→Report(s)→Verdict round per browser action, with evidence links; every `fail` Verdict has a DEFECT→FIX-REPORT→re-run chain.

### Phase 4 — Cross-Check Results / 多方核对

1. Read `references/workflow.md` § Three-Party Verification.
2. Compare observed frontend/backend/server results against `assets/acceptance-sheet.md`, using the Reports collected in Phase 3.5 as the source of truth for backend/database/server layers.
3. Use `scripts/verify_triad.py` with a task config for additional read-only verification; never let the script mutate data. Its output is one more Report, not a replacement for role feedback.
4. Mark each criterion pass/fail with evidence references.

**Gate**: Every criterion is marked with a pass/fail and an evidence link, consistent with the Phase 3.5 Verdicts.

### Phase 5 — Log Issues & Iterate / 记录问题与迭代

1. Read `references/issue-iteration.md`; record each failure in `assets/issue-log-template.md` with severity, root cause, owner role, fix, and verification.
2. On a `fail` Verdict, the verifier (AC/QA) sends the **DEFECT** message to the owner role; the owner returns a **FIX-REPORT**. Both are appended to the interaction log. This is the mandatory "failure → notify repair" step — the verifier never fixes the issue silently.
3. Fix one issue at a time, then re-run **that scenario and all scenarios sharing the same code path**, via a new Handoff→Report→Verdict round.
4. Append a new iteration entry; never delete the old record.

**Gate**: No open P0/P1 issues; every `fail` has a DEFECT→FIX-REPORT→re-run chain; every fixed issue has a verification record.

### Phase 6 — Full Regression & Sign-off / 全场景回归与签收

1. Re-run **every** scenario from Phase 1, not only the failed ones, each with a full Phase 3.5 interaction round.
2. Confirm the interaction log contains a Verdict for every browser action and that no round is missing a required checker's Report.
3. Fill `assets/final-report-template.md` following `references/final-gate.md`, attaching `evidence/<task-id>/interaction-log.md` as the collaboration record.
4. Obtain sign-off from participating roles; record it in the report.

**Gate**: All scenarios pass, all issues closed or explicitly waived, every step has a Verdict, and the report is signed.

## Resources / 资源索引

| Path | Purpose / 用途 |
|------|----------------|
| `references/roles-and-teams.md` | Role duties, team-building rules, default roster mapping / 角色职责、组队规则、默认人名映射 |
| `references/browser-automation.md` | Real-browser frontend verification with browser_probe.py; why GET is insufficient / 浏览器自动仿真前端验证规范、为何 GET 不够 |
| `references/interaction-protocol.md` | Handoff/Report/Clarify/Verdict/DEFECT/FIX-REPORT + CO's TASK/CHASE/ESCALATE messages, trigger matrix, round + failure-repair lifecycle / 消息类型（含 CO 督办）、触发矩阵、交互轮与失败修复闭环（执行内核） |
| `references/workflow.md` | Detailed six-phase workflow and three-party verification / 六阶段流程详解与三方核对 |
| `references/scenario-analysis.md` | Main/exception/boundary scenario patterns and examples / 主/异常/边界场景模式与示例 |
| `references/acceptance-criteria.md` | Layered acceptance-criteria templates / 分层验收标准模板 |
| `references/issue-iteration.md` | Issue taxonomy, iteration loop, regression scope / 问题分类、迭代环、回归范围 |
| `references/final-gate.md` | Final pass standard and sign-off / 最终通过标准与签收 |
| `assets/team-roster.json` | Replaceable role-to-name mapping / 可替换的角色人名映射 |
| `assets/session-board-template.md` | Discussion group board / 讨论小组看板 |
| `assets/interaction-log-template.md` | Append-only per-action message log (Handoff/Report/Verdict) / 按动作追加的消息日志模板 |
| `assets/scenario-worksheet.md` | Scenario analysis worksheet / 场景分析工作纸 |
| `assets/acceptance-sheet.md` | Acceptance criteria sheet / 验收标准表 |
| `assets/issue-log-template.md` | Issue log / 问题台账 |
| `assets/final-report-template.md` | Final acceptance report / 最终验收报告 |
| `scripts/browser_probe.py` | Generic browser automation probe: real click/fill/assert/screenshot + console errors / 通用浏览器自动仿真探针（真实点击/输入/断言/截图+控制台错误） |
| `scripts/verify_triad.py` | Read-only three-party verification runner / 只读三方核验脚本 |
| `AGENTS.md` | Tool-agnostic single-file agent config: roles, permissions, message protocol, workflow / 跨工具单文件智能体配置：角色、权限、消息协议、流程 |
| `README.md` | Open-source usage and contribution guide / 开源使用与贡献指南 |
| `CHANGELOG.md` | SemVer version history / 版本历史 |

## Relationship to Feature-Level Skills / 与功能级 skill 的关系

CollabQA is the **methodology layer**. Feature-level skills (e.g. a platform-specific browser acceptance skill) are **downstream instances** that plug product-specific selectors, URLs, and queries into these templates. Keep them separate: CollabQA defines *how* to test; an instance defines *what* to test for one product.

CollabQA 是**方法论层**；功能级 skill 是把具体的选择器、URL、查询填入模板的**下游实例**。两者分离：CollabQA 定义"怎么测"，实例定义"某产品测什么"。
