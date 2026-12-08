# Roles & Team Building / 角色与组队

## Purpose / 目的

Define role responsibilities, team-building rules, and the replaceable role-to-name mapping. Roles describe **accountabilities**, not a fixed headcount. A task may use two roles or ten.

定义角色职责、组队规则与可替换的角色人名映射。角色描述的是**责任**，不是固定人数。一个任务可以用两个角色，也可以十个。

## Core Roles / 核心角色

| Code | Role (EN) | 角色（中文） | Default name | Owns / 负责 |
|------|-----------|--------------|--------------|-------------|
| UI | UI Engineer | UI 工程师 | 小吕 (Lyu) | Visual consistency, layout, responsive behavior, screenshot evidence / 视觉一致性、布局、响应式、截图证据 |
| FE | Frontend Engineer | 前端工程师 | (assign) | Page behavior, form validation, state updates, API wiring / 页面行为、表单校验、状态更新、接口联调 |
| QA | Test Engineer | 测试工程师 | 小赵 (Zhao) | Scenario design, test execution, reproducibility, issue discovery / 场景设计、测试执行、可复现性、问题发现 |
| BE | Backend Engineer | 后端工程师 | 小王 (Wang) | API contracts, business rules, validation logic, fix implementation / 接口契约、业务规则、校验逻辑、修复实现 |
| SA | Server/Infrastructure Architect | 服务器架构工程师 | 小刘 (Liu) | Server/system state, SSH checks, resource limits, side-effect safety / 服务器系统状态、SSH 核验、资源限制、副作用安全 |
| PM | Product Manager | 产品经理 | 小缪 (Miao) | Business intent, rule correctness, scope decisions, priority / 业务意图、规则正确性、范围决策、优先级 |
| AC | Acceptance Engineer | 验收工程师 | 小张 (Zhang) | Acceptance criteria, final pass/fail, sign-off, report / 验收标准、最终通过判定、签收、报告 |
| DBA | Database Administrator | 数据库管理工程师 | 小孙 (Sun) | Schema, row-level data, migrations, query-based verification / 表结构、行级数据、迁移、查询核验 |
| CO | Coordinator / Facilitator | 流程主持人（协调员） | (assign) | Drive the process: pass information, decompose tasks, dispatch subtasks, chase every phase/round/subtask to completion, escalate blockers. Does **not** make pass/fail judgments (AC owns those). / 推进流程：传递信息、分解任务、下发子任务、督促每个环节/交互轮/子任务完成、升级阻塞；**不做**通过/失败判定（由 AC 负责） |

> **CO vs PM vs AC** — PM decides *what* the rule should be (business); AC decides *whether* it passes (judgment); CO makes sure *the work actually moves forward* (facilitation). In the smallest teams CO may be doubled by QA or AC, but the responsibilities stay distinct and must be recorded. 
> **CO vs PM vs AC** — PM 决定规则"是什么"（业务）；AC 决定"是否通过"（判定）；CO 确保"工作真的往前走"（推进）。最小团队中 CO 可由 QA 或 AC 兼任，但职责仍须区分并记录。

## Extensible Roles / 可扩展角色

Add any role the task needs; append it to the roster with a code, scope, and owner. Examples / 按任务补充角色，追加到名册并写明代号、范围、负责人。例如：

- SEC — Security Engineer / 安全工程师：权限、注入、敏感信息、审计日志。
- OPS — DevOps Engineer / 运维工程师：部署、配置、启动脚本、环境一致性。
- DATA — Data Analyst / 数据分析师：统计口径、报表数字、一致性校验。
- UX — UX Researcher / 用户体验研究员：流程可用性、文案清晰度。
- DOC — Technical Writer / 技术文档工程师：手册、使用说明、版本说明。

## Team-Building Rules / 组队规则

1. **Minimum sufficient group** — Include only roles whose scope the task touches. A pure display fix may need UI + FE + AC; a data-chain defect needs QA + BE + DBA + AC and usually FE + SA.
   **最小足够小组** — 只包含任务涉及的职责。纯展示修复可能只需 UI+FE+AC；数据链路缺陷需要 QA+BE+DBA+AC，通常还需 FE+SA。
2. **At least two roles, always an AC, and a CO** — Never run acceptance with a single role; Acceptance Engineer is mandatory and must be independent of the implementer where possible. A Coordinator (CO) must be designated to drive the process; it may be doubled by QA or AC in a small team, but must be written down.
   **至少两个角色，必有验收工程师与流程主持人** — 不得单角色验收；验收工程师必选并尽量独立于实现者。必须指定一名流程主持人（CO）推进流程；小团队可由 QA 或 AC 兼任，但必须写明。
3. **One driver, many reviewers** — One role drives the browser at a time; others review the same step from their own layer. Avoid simultaneous edits to the same artifact.
   **一人操作，多人核对** — 同一时刻只有一个角色驱动浏览器；其他角色从各自层面核对。避免多人同时改同一产物。
4. **Roster is recorded** — Write the roster into the session board before execution. Record who reviewed what.
   **名册留痕** — 执行前把角色名册写入看板，并记录谁核对了哪部分。
5. **Names are replaceable** — The default names are a convenience, not a requirement. Override them in `assets/team-roster.json` or in the session board.
   **人名可替换** — 默认人名只是便利，不是硬性要求。在 `assets/team-roster.json` 或看板中覆盖。

## Collaboration Mechanism / 协作机制

Collaboration is **message-driven**, not a set of people filling a document independently. Roles talk to each other in explicit rounds; see `references/interaction-protocol.md` for the full protocol. 
协作是**消息驱动**的，而不是一群人各自填文档。角色通过显式的一轮轮消息对话；完整协议见 `references/interaction-protocol.md`。

### Who talks to whom, and when / 谁在何时向谁发消息

| Situation / 情形 | Sender → Recipients / 发起→接收 | Message / 消息 |
|------------------|--------------------------------|----------------|
| Phase/subtask dispatch / 阶段或子任务下发 | **CO → any role** | **TASK** `T-*`: decompose the phase into subtasks and assign owner + deadline / 把阶段分解为子任务，指定责任人与时限 |
| Progress check / 进度督办 | **CO → owner of an open subtask/round** | **CHASE** `Q-*`: "subtask/round X still open, please report status" / "子任务/交互轮 X 未完成，请回报状态" |
| Blocker / 阻塞升级 | Any role → CO | **ESCALATE** `E-*`: blocked, need CO to reassign/unblock / 被阻塞，请主持人协调 |
| After a browser action / 一次浏览器动作后 | Driver (usually QA) → checker roles required by the action type / 操作人→动作类型决定的核验角色 | **Handoff** `H-*`: "I did X, check Y in Z, expect criterion C-*" / "我做了 X，请查 Y，期望 C-*" |
| Checker finished its check / 核验角色完成核验 | Each checker → driver + AC / 各核验角色→操作人+验收 | **Report** `R-*`: raw observation + evidence + match/mismatch / 原始观察+证据+符合/不符合 |
| A Report is unclear or missing / Report 不清或缺失 | Driver or AC → that checker / 操作人或 AC→该角色 | **Clarify** `C-*` → answered by a new Report / 追问→新 Report 回应 |
| All Reports are in / 所有 Report 到齐 | AC (with driver) → group / 验收（会同操作人）→小组 | **Verdict** `V-*`: per-layer consistency + pass/fail / 各层一致性+通过/失败 |
| Verdict is fail / 判定失败 | AC/QA (verifier) → owner role by root-cause layer / 验证角色→按根因层确定的责任人 | **DEFECT** `D-*`: symptom + expected criterion + evidence + reproduce + scope + severity / 现象+期望标准+证据+复现+影响范围+级别 |
| Owner fixed it / 责任人修复完成 | Owner role → AC/QA / 责任人→验证角色 | **FIX-REPORT** `FR-*`: root cause + fix + which scenarios to re-run / 根因+修复+需重跑的场景 |
| After FIX-REPORT / 收到修复反馈 | QA (driver) → original checker roles / 操作人→原核验角色 | New `H-*` round → `R-*` → new `V-*`; issue closes only when re-run passes / 新一轮 Handoff→Report→Verdict；重跑通过才关闭问题 |

**Required checkers by action / 按动作确定必通知角色**：state change 状态变更 → BE+DBA+SA；data write 数据写入 → DBA；system side effect 系统副作用 → SA；visual change 视觉变更 → UI+FE；identity/duplicate 身份判定 → BE+DBA+PM. Full trigger matrix in `references/interaction-protocol.md`. 完整触发矩阵见协议文档。

### Supporting actions / 辅助动作

Roles also perform these within their own scope, recorded with role + timestamp + what/why / 角色还在自身范围内执行以下动作，记录角色+时间+改了什么/为什么：

- **Discuss** — Review scenarios/criteria and raise concerns in the session board. / 在看板中评审场景与标准并提出疑问。
- **Cross-check** — Verify results from own layer (the source of a Report). / 从自身层面核验（即 Report 的来源）。
- **Modify** — Update an artifact in own scope with a revision note. / 在自身职责范围内更新产物并写修订说明。

## Default Roster Mapping / 默认名册映射

See `assets/team-roster.json`. It is intentionally plain JSON so teams can edit it without reading code. / 见 `assets/team-roster.json`。刻意使用纯 JSON，团队无需读代码即可编辑。
