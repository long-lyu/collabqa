# Changelog / 版本历史

All notable changes to CollabQA are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/) and versions follow [SemVer](https://semver.org/).
CollabQA 的所有重要变更记录于此。格式遵循 Keep a Changelog，版本遵循 SemVer。

## Version update convention / 版本更新约定

- **MAJOR** — incompatible changes to the workflow, template schema, or config format. / 流程、模板结构或配置格式发生不兼容变更。
- **MINOR** — new roles, phases, templates, checks, or backward-compatible guidance. / 新增角色、阶段、模板、检查项，或向后兼容的指引。
- **PATCH** — wording fixes, typo corrections, small clarifications. / 文案修订、错别字、小幅澄清。
- Every change must be appended here with date and scope. Never rewrite past entries. / 每次变更必须在此追加日期与范围，不改写历史条目。
- After editing, re-run the skill validator and re-test `verify_triad.py` with `--demo`. / 修改后重新运行 skill 校验，并用 `--demo` 复测脚本。

---

## [1.0.0] - 2026-12-07

### Added / 新增
- Initial six-phase collaborative acceptance workflow: team forming, scenario analysis, plan & criteria, browser execution, cross-check & iteration, full regression & sign-off.
  初始六阶段协作验收流程：组队、场景分析、方案与标准、浏览器执行、核对与迭代、全场景回归与签收。
- Role model with 8 core roles (UI/FE/QA/BE/SA/PM/AC/DBA), extensible roles, and replaceable name mapping (`assets/team-roster.json`).
  角色模型：8 个核心角色、可扩展角色、可替换人名映射。
- Three-bucket scenario analysis (main/exception/boundary) with a feature-agnostic scenario pattern library and an identity-rule template.
  三类场景分析（主/异常/边界），含功能无关的场景模式库与身份判定规则模板。
- Layered acceptance criteria templates (frontend / database / server / audit) with reviewer assignment.
  分层验收标准模板（前端/数据库/服务器/审计）及评审分工。
- Issue taxonomy (P0-P3), one-fix-at-a-time iteration loop, shared-code-path regression rule, and waiver policy.
  问题分级、一次一修迭代环、共享代码路径回归规则、豁免策略。
- Final gate checklist and reusable acceptance report template.
  最终通过标准清单与可复用验收报告模板。
- Generic read-only three-party verifier `scripts/verify_triad.py` with HTTP/SQL/command checks and safety deny-lists.
  通用只读三方核验脚本，含 HTTP/SQL/命令检查与写操作拒绝名单。
- Bilingual (EN/中文) documentation and MIT license.
  中英双语文档与 MIT 协议。

### Notes / 说明
- CollabQA is deliberately feature-agnostic. Concrete product scenarios belong in downstream feature-level skills, not in this methodology layer.
  CollabQA 刻意保持功能无关。具体产品场景属于下游功能级 skill，不属于本方法论层。
- Feature-level skills remain downstream instances; CollabQA defines HOW to test, an instance defines WHAT to test for one product.
  功能级 skill 仍为下游实例；CollabQA 定义"怎么测"，实例定义"某产品测什么"。

## [1.0.1] - 2026-12-07

### Fixed / 修复
- Removed concrete feature scenarios (account creation, identity fields, specific API/SQL examples) from the methodology layer; replaced with generic scenario patterns and `<placeholder>` values. CollabQA now contains no product-specific business scenario.
  从方法论层移除了具体功能场景（账号创建、身份字段、具体 API/SQL 示例），改为通用场景模式与 `<占位符>`。CollabQA 现在不含任何产品特定的业务场景。

## [1.2.0] - 2026-12-08

### Added / 新增
- **Coordinator (CO) role** — a dedicated facilitator that keeps the process moving: decomposes phases into subtasks and dispatches them (`TASK`), chases unanswered messages / overdue subtasks (`CHASE`), accepts blocker reports (`ESCALATE`), and confirms each phase's subtasks are closed before its gate. CO explicitly does **not** make pass/fail judgments (AC owns those). Roles are distinct from PM (business rules) and AC (verdict); CO may be doubled by QA/AC in small teams but must be recorded.
  **流程主持人（CO）角色**：专职推进流程——分解并下发子任务（`TASK`）、督办未回应消息/超时子任务（`CHASE`）、接收阻塞上报（`ESCALATE`）、gate 前确认子任务关闭。CO 明确**不做**通过/失败判定（AC 负责）。与 PM（业务规则）、AC（判定）职责区分；小团队可由 QA/AC 兼任但必须写明。
- Three CO messages (`TASK`/`CHASE`/`ESCALATE`) added to `references/interaction-protocol.md` and the who-talks-to-whom table in `roles-and-teams.md`; coordinator task board added to `assets/session-board-template.md`; CO added to `team-roster.json` (v1.2.0, must_include AC+CO).
  交互协议与角色消息表新增 CO 的三种消息；看板模板新增主持人任务看板；`team-roster.json` 加入 CO（v1.2.0，must_include AC+CO）。

### Added / 新增 (browser automation)
- **Browser automation for frontend verification** (`references/browser-automation.md` + `scripts/browser_probe.py`): frontend-layer criteria must now be verified through a real browser (real click/fill/select/assert/screenshot + console/pageerror capture), not an HTTP GET of the data source. GET cannot prove a click fired, an input was captured, a validation ran, or that a silent JS error broke the flow. The generic probe is config-driven (`--demo` prints a sample) and feature-agnostic.
  **前端验证强制浏览器自动仿真**：前端层标准必须通过真实浏览器核验（真实点击/输入/断言/截图 + console/pageerror 捕获），不能用数据源 GET 代替。GET 无法证明点击触发、输入捕捉、校验执行或静默 JS 错误。通用探针配置驱动、`--demo` 可看示例、功能无关。

### Changed / 变更
- SKILL.md (principle 3, Phase 3, resources), workflow.md Phase 3, README (EN/中文) updated: real browser automation is mandatory, GET is auxiliary only.
  相关文档同步更新：前端验证必须用浏览器自动化，GET 仅作辅助。

## [1.1.2] - 2026-12-08

### Added / 新增
- `references/acceptance-criteria.md` gains a **Cross-Layer Same-Name Field** section: before asserting "frontend X == database X", BE/PM must confirm the semantics of X in each layer, or write two layer-specific criteria. Derived from a real v1.1.1 dry run where a frontend `active` (30-day activity) vs database `active` (not-disabled) equality criterion produced a false failure.
  `acceptance-criteria.md` 新增**跨层同名字段**小节：写"前端 X == 数据库 X"前须先确认各层语义，否则写两条分层标准。源于 v1.1.1 真实演练中前端 active（30天活跃度）与数据库 active（未停用）相等断言导致的假失败。

### Notes / 说明
- Dry run `evidence/20261208-collabqa-live/interaction-log.md` (project-local, not shipped in the skill zip) demonstrated the full Handoff→Report→Clarify→Verdict + DEFECT→FIX-REPORT→re-run loop on real read-only data; protocol landed successfully with zero side effects.
  演练 `evidence/20261208-collabqa-live/interaction-log.md`（项目内产物，不随 skill zip 发布）在真实只读数据上完整走通 Handoff→Report→Clarify→Verdict + DEFECT→FIX-REPORT→重跑闭环，协议成功落地且零副作用。

## [1.1.1] - 2026-12-08

### Added / 新增
- **Failure → notify-repair messages**: two new message types in `references/interaction-protocol.md` — **DEFECT** (`D-*`): sent by the verifier (AC/QA) to the owner role chosen by root-cause layer, carrying symptom, violated criterion, evidence, reproduction steps, affected scope, severity; **FIX-REPORT** (`FR-*`): the owner's reply with confirmed root cause, fix, and scenarios to re-run. The round lifecycle and the log template now include the `fail → DEFECT → FIX-REPORT → new round → new Verdict` chain; the issue closes only on a passing re-run.
  **失败→通知修复消息**：协议新增两种消息——**DEFECT**（验证角色按根因层发责任角色，含现象/标准/证据/复现/范围/级别）、**FIX-REPORT**（责任人回根因/修复/需重跑场景）。交互轮生命周期与日志模板纳入 `fail→DEFECT→FIX-REPORT→新一轮→新 Verdict` 闭环，重跑通过才关闭问题。
- `roles-and-teams.md` who-talks-to-whom table now spells out the verifier→owner→verifier repair handoff; SKILL.md Phase 3.5/Phase 5, workflow.md and README (EN/中文) updated accordingly.
  `roles-and-teams.md` 消息表补充"验证→责任→验证"修复移交；SKILL.md Phase 3.5/Phase 5、workflow.md、README 中英同步更新。

## [1.1.0] - 2026-12-08

### Added / 新增
- **Role Interaction Protocol** (`references/interaction-protocol.md`): the missing collaboration kernel. Defines three structured messages — Handoff (driver tells checkers what/where/expect), Report (checker returns raw evidence + match/mismatch), Verdict (AC decides pass/fail per layer) — plus optional Clarify for in-step iteration.
  **角色交互协议**：补齐此前缺失的协作内核。定义三种结构化消息——Handoff（操作人告知核验角色查什么/去哪/期望）、Report（核验角色返回原始证据+符合/不符合）、Verdict（验收按层判定通过/失败），并含可选 Clarify 用于单步内追问迭代。
- **Trigger matrix** mapping action type → required checker roles (state change → BE+DBA+SA; data write → DBA; system side effect → SA; visual → UI+FE; identity → BE+DBA+PM), so every action knows who must be told.
  **触发矩阵**：动作类型→必通知核验角色（状态变更→BE+DBA+SA；数据写入→DBA；系统副作用→SA；视觉→UI+FE；身份判定→BE+DBA+PM），让每个动作明确该通知谁。
- **Interaction log template** (`assets/interaction-log-template.md`): append-only, one Handoff→Report(s)→Verdict block per browser action, with an issue-link section for fail→re-run.
  **交互日志模板**：只追加，每个浏览器动作一个 Handoff→Report(s)→Verdict 区块，含失败重跑的问题关联区。
- **Phase 3.5 (Role Interaction Round)** inserted between browser execution and cross-check; every step must reach a Verdict before advancing. Cross-check (Phase 4) now consumes interaction-log Reports; sign-off (Phase 6) requires a Verdict per step and archives the log.
  在浏览器执行与多方核对之间插入 **Phase 3.5（角色交互轮）**；每步必须到达 Verdict 才能推进。Phase 4 改用交互日志 Report 作为事实来源；Phase 6 要求每步有 Verdict 并归档交互日志。

### Changed / 变更
- `roles-and-teams.md` collaboration mechanism rewritten from static "discuss/cross-check/modify" into an explicit who-talks-to-whom/when message map; `session-board-template.md` gains a Message Flow Map and interaction-log reference.
  `roles-and-teams.md` 协作机制由静态"讨论/核对/修改"改写为明确的"谁在何时向谁发消息"映射；`session-board-template.md` 增加消息流转登记表与交互日志引用。
- `README.md` (EN/中文) documents the message-driven interaction, the 4.5 phase, and the two new files in the directory layout.
  `README.md` 中英双语补充消息驱动交互、4.5 阶段与目录结构中的两个新文件。

### Notes / 说明
- Backward compatible: the original six phases and all templates remain; Phase 3.5 is an embedded execution kernel, not a renumbering of existing phases in the core workflow.
  向后兼容：原六阶段与所有模板保留；Phase 3.5 是内嵌执行内核，不改变 workflow 中既有阶段编号。
- Still feature-agnostic: all examples in the new protocol use `<placeholder>` values; no product-specific scenario was introduced.
  仍保持功能无关：新协议中的示例全部使用 `<占位符>`，未引入任何产品特定场景。
