# CollabQA

**Collaborative Acceptance Testing Workflow for Websites & Platforms**
**网站与平台开发的多角色协作验收方法论**

[中文](#中文说明) · [English](#english)

---

## English

### What is CollabQA?

CollabQA is a reusable, open-source, methodology-first skill for acceptance testing in website/platform development. It is **feature-agnostic**: it does not hard-code any product, page, API, or database schema. Instead it provides the workflow, role model, templates, and a read-only verification script that any team can plug concrete details into.

It turns an ad-hoc test ("go check the new feature") into a repeatable, auditable process:

> form a discussion group → analyze main/exception/boundary scenarios → define plan and acceptance criteria first → verify step by step in a real browser → **run a role-to-role message round per action (Handoff → Report → Verdict)** → cross-check frontend/backend/database/server → log issues and iterate → run full-scenario regression → sign off.

Roles genuinely **interact**: after each browser action the driver sends a Handoff telling checkers what to inspect and where; checkers return evidence-bearing Reports; the AC issues a Verdict. This message flow, not a passively shared document, is what makes the collaboration auditable. See `references/interaction-protocol.md`.

### Scope / When to use

- Feature acceptance before release.
- Defect regression that must be reproducible and three-party verified.
- Tests that must be driven through a real browser as a user, not via API shortcuts.
- Tasks requiring multiple roles (UI, frontend, backend, DBA, server, QA, PM, acceptance) to discuss and sign off.
- Teams that want a versioned, shareable test methodology.

Not for: pure unit tests, static code review, or a single read-only query.

### Trigger phrases

`test with CollabQA flow` · `run the acceptance workflow` · `organize a multi-role test`
`按 CollabQA 流程测试` · `按验收流程测试` · `组建角色小组验收`

### Roles

| Code | Role | Can be replaced by |
|------|------|--------------------|
| UI | UI Engineer | any visual/frontend reviewer |
| FE | Frontend Engineer | any client-side developer |
| QA | Test Engineer | any tester |
| BE | Backend Engineer | any API developer |
| SA | Server/Infrastructure Architect | any ops/infra engineer |
| PM | Product Manager | any business owner |
| AC | Acceptance Engineer | any independent signer |
| DBA | Database Administrator | any data engineer |
| CO | Coordinator / Facilitator | any QA lead / Scrum Master / process owner |

Plus extensible roles (SEC, OPS, DATA, UX, DOC). Not all roles must participate; **at least two roles, always including AC and a CO** (CO may be doubled by QA/AC in small teams). The CO drives the process — task decomposition (`TASK`), progress chasing (`CHASE`), blocker handling (`ESCALATE`) — but never makes pass/fail judgments. Names are replaceable via `assets/team-roster.json`.

See `references/roles-and-teams.md` for duties and team-building rules.

### The six phases

1. **Form the team** — map the task to the minimum sufficient roles; record the roster, designate the CO, and set up the task board.
2. **Analyze scenarios** — main / exception / boundary. Supplement: supplementary-create for an existing entity, duplicate entry, multiple entries, incomplete identity (suspected), remote failure.
3. **Plan & acceptance criteria** — measurable pass/fail assertions per layer, reviewed by the group.
4. **Execute in browser** — one isolated action at a time, real user path, screenshot evidence for each step.
4.5. **Role interaction round** (execution kernel) — for every action: Handoff to required checkers → Reports with evidence → (Clarify) → AC Verdict; a fail opens an issue and re-runs a new round.
5. **Cross-check & iterate** — three-party verification grounded in the interaction-log Reports, issue log, one-fix-at-a-time, shared-code-path regression.
6. **Full regression & sign-off** — re-run ALL scenarios, no open P0/P1, every step has a Verdict, evidence and interaction log archived, signed report.

Detailed workflow: `references/workflow.md`.

### Key principles

- Plan before execution. Small isolated actions. **Real browser automation** (GET cannot prove a click fired).
- Three-party cross-check (frontend / database / server).
- **Message-driven multi-role interaction**: per-action Handoff → Report(s) → Clarify (if needed) → Verdict, logged in `evidence/<task-id>/interaction-log.md`; a trigger matrix decides who must check what.
- **Failure → notify repair loop**: a `fail` Verdict sends a DEFECT message (verifier → owner role by root-cause layer) with symptom/evidence/reproduce/scope; the owner replies with a FIX-REPORT, which triggers a new verification round; the issue closes only when the re-run passes.
- Multi-role collaboration with recorded discussion.
- **Strict identity rule**: all agreed key fields must match; incomplete matches are "suspected", never auto-merged.
- Evidence by default. Append-only iteration.

### Directory layout

```
collabqa/
├── SKILL.md                       # main workflow & triggers
├── AGENTS.md                      # tool-agnostic single-file agent config (cross-tool)
├── README.md                      # this file
├── CHANGELOG.md                   # SemVer history
├── LICENSE                        # MIT
├── references/
│   ├── roles-and-teams.md         # duties, team-building, who-talks-to-whom map
│   ├── interaction-protocol.md    # Handoff/Report/Clarify/Verdict/DEFECT/FIX-REPORT + CO TASK/CHASE/ESCALATE, trigger matrix, round lifecycle
│   ├── browser-automation.md      # real-browser frontend verification; why GET is insufficient
│   ├── workflow.md                # six phases, three-party verification, evidence naming
│   ├── scenario-analysis.md       # main/exception/boundary patterns + worked example
│   ├── acceptance-criteria.md     # measurable criteria templates
│   ├── issue-iteration.md         # severity, iteration loop, regression scope, waivers
│   └── final-gate.md              # final pass standard + reusable report template
├── assets/
│   ├── team-roster.json           # replaceable role→name mapping
│   ├── session-board-template.md  # discussion group board + message flow map
│   ├── interaction-log-template.md# append-only per-action Handoff/Report/Verdict log
│   ├── scenario-worksheet.md      # scenario analysis worksheet
│   ├── acceptance-sheet.md        # acceptance criteria sheet
│   ├── issue-log-template.md      # issue log
│   └── final-report-template.md   # final acceptance report
├── scripts/
│   ├── browser_probe.py           # generic browser automation: real click/fill/assert/screenshot + console errors
│   └── verify_triad.py            # generic read-only three-party verifier
```

### The verifier

`verify_triad.py` runs declarative checks across three layers from a JSON config. It is strictly **read-only**: HTTP GET/HEAD only, SQL SELECT/SHOW/PRAGMA/EXPLAIN only, and a deny-list for mutating shell commands.

```bash
python scripts/verify_triad.py --demo
python scripts/verify_triad.py --config evidence/20261207-xxx/triad-config.json \
    --json-out evidence/20261207-xxx/triad.json
```

Its output is evidence, not a replacement for browser observation.

### Relationship to feature-level skills

CollabQA is the **methodology layer**. Feature-level skills are **downstream instances** that plug product-specific selectors, URLs, and queries into these templates. Keep them separate: CollabQA defines *how* to test; an instance defines *what* to test for one product.

### Contributing & versioning

- Versions follow [SemVer](https://semver.org/): `MAJOR.MINOR.PATCH`.
- Add new scenarios/templates append-only; never overwrite history.
- Update `CHANGELOG.md` with every change.
- Keep SKILL.md lean; put details in `references/`.
- Open a PR with: what changed, why, scenarios affected, and verification result.

### License

MIT — see `LICENSE`.

---

## 中文说明

### CollabQA 是什么？

CollabQA 是一个可复用、开源、方法论优先的网站/平台验收 skill。它**不绑定具体功能**：不写死任何产品、页面、接口或表结构，而是提供流程、角色模型、模板和一个只读核验脚本，团队把具体信息填进去即可使用。

它把零散的测试（"你去看看新功能"）变成可复现、可审计的流程：

> 组建小组 → 分析主/异常/边界场景 → 先定方案与验收标准 → 浏览器逐步操作 → **每个动作触发一轮角色对话（Handoff → Report → Verdict）** → 前端/后端/数据库/服务器多方核对 → 记录问题并迭代 → 全场景回归 → 签收。

角色之间是真正**对话**的：每次浏览器动作后，操作人发出 Handoff 告诉核验角色查什么、去哪查；核验角色带证据返回 Report；验收工程师给出 Verdict。正是这套消息流（而非被动共享的文档）让协作可审计。见 `references/interaction-protocol.md`。

### 适用范围与触发

- 功能上线前验收；缺陷回归（需可复现、三方核对）。
- 必须以真实用户路径在浏览器操作、不能用接口抄近路的测试。
- 需要多角色（UI、前端、后端、DBA、服务器、测试、产品、验收）协同讨论并签收的任务。
- 团队希望沉淀可版本化、可分享的测试方法论。

不适用于：纯单元测试、静态代码审查、单次只读查询。

触发词：`按 CollabQA 流程测试`、`按验收流程测试`、`组建角色小组验收`。

### 角色

UI 工程师、前端工程师、测试工程师、后端工程师、服务器架构工程师、产品经理、验收工程师、数据库管理工程师、流程主持人（CO），以及可扩展角色。不要求全员参与，但**至少两个角色且必须有验收工程师（AC）与流程主持人（CO）**（小团队 CO 可由 QA/AC 兼任）。CO 负责推进流程——任务分解（`TASK`）、进度督办（`CHASE`）、阻塞处理（`ESCALATE`）——但不做通过/失败判定。人名通过 `assets/team-roster.json` 替换，默认映射来自本团队（小吕/小赵/小王/小刘/小缪/小张/小孙）。

### 六阶段

1. 组建小组：选最小足够角色，记录名册、指定 CO、建立任务看板。
2. 场景分析：主场景/异常场景/边界场景（含补充创建、重复录入、多条录入、身份不全的疑似匹配、远端失败）。
3. 定方案与验收标准：每层写可判定通过/失败的断言，小组评审。
4. 浏览器操作：一次一个隔离动作，真实用户路径，每步截图。
4.5 角色交互轮（执行内核）：每个动作都走一遍——向必通知角色发 Handoff → 各方带证据回 Report →（必要时 Clarify 追问）→ 验收写 Verdict；失败则开问题并重跑新一轮。
5. 多方核对与迭代：以交互日志中的 Report 为事实来源做三方核对、问题台账、一次只修一个、共享代码路径回归。
6. 全场景回归与签收：重跑全部场景，无未关闭 P0/P1，每步都有 Verdict，证据与交互日志归档，报告签收。

### 核心原则

方案先行、小动作隔离、**浏览器自动仿真**（GET 无法证明点击真的发生）、三方核对、**消息驱动的多角色交互**（每个动作 Handoff→Report→Clarify（如需）→Verdict，记入 `evidence/<task-id>/interaction-log.md`，触发矩阵决定谁核验什么）、**失败→通知修复闭环**（fail 时验证角色发 DEFECT 给责任角色，责任人回 FIX-REPORT 触发重跑，重跑通过才关闭问题）、多角色协同、**严格身份规则**（关键字段全部一致才算同一，信息不全只标"疑似"不自动合并）、证据留证、增量迭代。

### 目录结构、脚本用法、版本与贡献

见上方英文部分，结构一致。`verify_triad.py` 严格只读（HTTP 仅 GET/HEAD，SQL 仅只读语句，命令有写操作拒绝名单）。版本遵循 SemVer，变更写入 `CHANGELOG.md`。

### 开源协议

MIT — 见 `LICENSE`。
