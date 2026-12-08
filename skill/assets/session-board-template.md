# Session Board — <task-id> / 讨论小组看板

## 0. Task / 任务
- Feature / 功能: <...>
- Version / 版本: <...>
- Acceptance scope / 验收范围: <in scope>
- Out of scope / 不在范围: <...>

## 1. Role Roster / 角色名册

| Code | Role | Name / 姓名 | Scope in this task / 本任务职责 | Participating? |
|------|------|-------------|--------------------------------|----------------|
| UI | UI Engineer | | | yes/no |
| FE | Frontend Engineer | | | yes/no |
| QA | Test Engineer | | | yes/no |
| BE | Backend Engineer | | | yes/no |
| SA | Server Architect | | | yes/no |
| PM | Product Manager | | | yes/no |
| AC | Acceptance Engineer | | | yes/no |
| DBA | Database Administrator | | | yes/no |
| CO | Coordinator / 流程主持人 | | | yes/no |
| ... | <custom role> | | | yes/no |

Team rule check / 组队规则检查：
- At least 2 participating roles / 至少 2 个参与角色: [ ]
- AC participates / 验收工程师参与: [ ]
- CO designated (may be doubled by QA/AC) / 已指定流程主持人（可由 QA/AC 兼任）: [ ]
- AC independent of implementer / 验收独立于实现者: [ ]

## 2. Discussion Log / 讨论记录

| # | Role | Phase | Topic | Concern / Decision | Timestamp |
|---|------|-------|-------|--------------------|-----------|

## 3. Review Assignments / 评审分工

| Artifact | Reviewer roles | Reviewed? |
|----------|----------------|-----------|
| Scenario worksheet / 场景工作纸 | | |
| Acceptance sheet / 验收标准表 | | |
| Issue log / 问题台账 | | |
| Final report / 最终报告 | | |

## 4. Collaboration Notes / 协作说明
- Browser driver / 浏览器操作人: <role>
- One-action-at-a-time confirmed / 确认小动作隔离: [ ]
- Evidence directory / 证据目录: `evidence/<task-id>/`
- Interaction log / 交互日志: `evidence/<task-id>/interaction-log.md` (from `interaction-log-template.md`)
- Message-driven rounds enabled / 启用消息驱动交互轮: [ ]

## 4b. Coordinator Task Board / 主持人任务看板（CO owns / CO 负责）

| Task id | Phase/round | Subtask / 子任务 | Owner | Deliverable | Deadline | Status (open/done/blocked) | Chase/Escalate ids |
|---------|-------------|------------------|-------|-------------|----------|---------------------------|--------------------|
| T-P3-1 | Phase 3.5/S01 | <...> | <role> | <...> | <...> | open | Q-.. / E-.. |

## 5. Message Flow Map / 消息流转登记

Expected roles per action type (from `references/interaction-protocol.md` trigger matrix). Fill before execution; tick when the round's Verdict is recorded. 
执行前按触发矩阵填写每种动作涉及的核验角色；交互轮 Verdict 记录后打勾。

| Scenario / step | Action type | Handoff from → to | Reports expected / 期望 Report | Verdict done? |
|-----------------|-------------|-------------------|--------------------------------|---------------|
| S01/step3 | state change | QA → BE,DBA,SA | BE,DBA,SA | [ ] |
| <...> | <...> | <...> | <...> | [ ] |

> The detailed message content lives in the interaction log, not here. This map only tracks which rounds should exist.
> 详细消息内容在交互日志中，此处只跟踪应存在哪些交互轮。
