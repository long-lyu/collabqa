# Scenario Analysis / 场景分析

## Purpose / 目的

Turn a vague test request ("test this feature") into a complete, testable scenario set. Complete coverage means main + exception + boundary scenarios; testing only the happy path is not acceptance.

把模糊的测试请求（"测一下某功能"）转成完整、可测的场景集合。完整覆盖 = 主场景 + 异常场景 + 边界场景；只测正常路径不算验收。

## The Three Buckets / 三类场景

### 1. Main Scenarios / 主场景

The intended happy path from a clean state. Questions to ask / 从干净状态出发的预期正常路径。要问：

- What is the primary user goal? / 用户的主要目标是什么？
- What is the shortest successful path? / 最短成功路径是什么？
- What does success look like in each layer? / 各层面的成功表现是什么？

Example pattern / 示例模式：first-time create of a new entity with complete information. / 信息齐全时首次创建一个新实体。

### 2. Exception Scenarios / 异常场景

Cases where something goes wrong and the system must respond correctly. Enumerate / 出错时系统必须正确响应的情况。列举：

- **Input failure** — required field empty, invalid format, wrong type. / 录入失败：必填为空、格式错误、类型错误。
- **Duplicate entry** — same unique key submitted twice; must be rejected or merged by rule. / 重复录入：同一唯一键提交两次；按规则拒绝或合并。
- **Conflict** — entity already exists on a related target; must warn and block or mark suspected. / 冲突：实体在关联目标已存在；必须提示并拦截或标记疑似。
- **Failure mid-way** — an operation fails on one target; partial success must be reported honestly. / 中途失败：某目标上操作失败；部分成功必须如实报告。
- **Permission denied** — unauthorized role attempts the action. / 权限不足：无权限角色尝试操作。
- **Connection loss** — remote system unreachable; no silent success. / 连接失败：远端不可达；不得静默报成功。

### 3. Boundary Scenarios / 边界场景

Cases at the edges of identity, cardinality, and state. Enumerate / 身份、数量、状态边界上的情况。列举：

- **Supplementary create for existing entity** — an entity already exists with partial information; the new action must enrich the existing record, not create a second one. / 已有实体补充创建：实体已存在但信息不全；新动作必须补充原记录，不产生第二条。
- **Multiple entries at once** — bulk create/update; check per-item results and no cross-contamination. / 多条录入：批量创建/更新；检查逐条结果、无交叉污染。
- **Incomplete identity** — only some key fields present; must be "suspected", never auto-merged. / 身份信息不全：只有部分关键字段；必须标记"疑似"，不得自动合并。
- **Empty / overlong / special-character fields** — validation boundaries. / 空值、超长、特殊字符：校验边界。
- **Concurrent operations** — two users act on the same record. / 并发操作：两个用户同时操作同一记录。
- **Repeated execution (idempotency)** — run the same action twice; outcome must remain correct. / 重复执行（幂等）：同一动作执行两次；结果仍正确。

## Scenario Pattern Library / 场景模式库

The following are **generic scenario patterns**, not tied to any feature. Plug in your own entities and rules when filling the worksheet. Patterns are reusable across domains; only the concrete entity names change.
以下是**通用场景模式**，不绑定任何具体功能。填写工作纸时替换为你自己的实体与规则。这些模式可跨领域复用，只有具体实体名称不同。

| ID | Type | Scenario pattern / 场景模式 | Key expectation / 关键预期 |
|----|------|------------------------------|---------------------------|
| — | main | First-time creation of a new entity with complete information / 信息齐全时首次创建新实体 | Exactly one new record; UI shows one card; DB shows one row; external system shows one entity / 恰好一条新记录；前端一张卡；数据库一行；外部系统一个实体 |
| — | main | Creation targeting multiple destinations / 面向多个目标的创建 | One logical record with multiple targets; per-target results reported / 一条逻辑记录多目标；逐目标报告结果 |
| — | exception | Required field missing / 必填字段缺失 | Form blocks submit with a clear message; no write occurs / 表单拦截并提示；不产生写入 |
| — | exception | Duplicate unique key submitted / 唯一键重复提交 | Rejected or merged according to the defined rule; no second row / 按既定规则拒绝或合并；无第二行 |
| — | exception | Remote target unreachable / 远端目标不可达 | Failure surfaced; record state consistent; retry-safe / 失败可见；记录状态一致；可安全重试 |
| — | boundary | Supplementary creation on an existing entity with partial data / 对信息不全的已有实体做补充创建 | Existing record enriched in place; no new record; no duplicate external entity / 原记录就地补齐；无新记录；无重复外部实体 |
| — | boundary | Partial identity fields present / 身份字段部分缺失 | Marked "suspected"; target NOT auto-blocked; human confirmation required / 标记"疑似"；不自动禁用目标；需人工确认 |
| — | boundary | Multiple entries in one submission / 一次提交多条 | Each entry validated independently; partial failure reported / 逐条独立校验；部分失败如实报告 |
| — | boundary | Repeated execution of the same action / 同一动作重复执行 | Idempotent; outcome remains correct / 幂等；结果保持正确 |

**How to use this library**: copy only the patterns relevant to your feature into the worksheet, assign stable IDs (S01, S02...), and fill in concrete preconditions, actions, and three-layer expectations. Remove patterns that do not apply.
**使用方法**：只把与你的功能相关的模式复制到工作纸，分配稳定 ID（S01、S02…），填写具体前置条件、动作与三层预期。删除不适用的模式。

## Identity Rule Template / 身份判定规则模板

Copy and fill for any entity that can appear in multiple places / 对可能多处出现的实体，复制并填写：

```
Entity: <entity type>
Key fields for SAME identity: <field A> + <field B> + <field C>
Rule: all listed key fields must be present and equal.
If any key field is missing or unequal -> "suspected", NOT same identity.
Consequences of SAME: <merge / disable target / group display>
Consequences of SUSPECTED: <warn only / require human confirmation>
```

This template directly prevents the common defect where a single shared attribute is treated as proof of identity.
该模板直接防止"单一相同属性即判定同一身份"的常见缺陷。

## Coverage Checklist / 覆盖清单

- [ ] At least one main scenario / 至少一个主场景
- [ ] At least one scenario per exception type relevant to the feature / 每种相关异常类型至少一个场景
- [ ] Supplementary-create / existing-entity scenario if the feature supports add operations / 若功能支持新增，必须有补充创建场景
- [ ] Duplicate and multiple-entry scenarios / 重复与多条场景
- [ ] Identity edge case if records can be aggregated / 若记录可聚合，必须有身份边界场景
- [ ] Every scenario has expected results in all three layers / 每个场景都有三层预期结果
- [ ] Every scenario has a cleanup plan / 每个场景都有清理方案
