# Acceptance Criteria / 验收标准

## Purpose / 目的

Define measurable, layer-specific criteria. A criterion must be checkable as pass/fail with evidence; vague words like "correct", "normal", or "looks right" are forbidden.
定义可度量、分层的验收标准。每条标准必须能用证据判定通过/失败；禁止使用"正确""正常""看起来没问题"等模糊词。

## Template per Criterion / 单条标准模板

```
ID: AC-<scenario-id>-<number>
Scenario: <S01>
Layer: frontend | database | server | audit
Assertion: <measurable statement>
Evidence: <screenshot / query output / command output path>
Reviewer role: <role code>
Result: PASS | FAIL | BLOCKED
```

## Layer: Frontend / 前端层

Good criteria / 合格标准：

- "Exactly one card is displayed after searching `<value>`." / 搜索某值后只显示一张卡片。
- "The card shows `<field A>`, `<field B>`, `<field C>` with submitted values." / 卡片显示提交的三项字段值。
- "An option already held by the same entity is tagged `<supplementary label>` and remains selectable." / 同一实体已占用的选项显示约定标签且仍可选。
- "An option held by a different entity is disabled with tooltip `<occupied text>`." / 其他实体占用的选项置灰并提示约定文案。
- "A suspected match is tagged `<suspected label>` and is NOT disabled." / 疑似匹配标记约定标签且不置灰。
- "Save → preview → confirmation dialog appear in order; the dialog lists only selected targets." / 保存→预演→确认弹窗依次出现；弹窗只列本次选中目标。
- "Success toast text is `<expected text>`." / 成功提示文案为约定文本。

Bad criteria / 不合格标准：
- "UI looks correct." / "界面看起来正确。"
- "Data is displayed properly." / "数据显示正常。"

## Layer: Backend / Database / 后端与数据库层

Good criteria / 合格标准：

- "`<table>` has exactly one row where `<key field>=<value>`; `<field A/B/C>` equal submitted values." / 表中键字段等于某值的行恰好一条，字段值等于提交值。
- "No stale row from a legacy source remains for `<entity>` after supplementary creation." / 补充创建后不残留旧来源的行。
- "The entity's primary key uses the canonical form `<key pattern>`; no stale alternate key remains." / 主键使用约定规范形式，无残留旧键。
- "`<log table>` has one `success` row per target." / 每个目标一条成功日志。
- "Audit log contains the operation without sensitive plaintext values." / 审计日志含操作且不含敏感明文值。
- "A duplicate submission is rejected with HTTP `<code>` and message containing `<expected text>`." / 重复提交返回约定状态码且消息含约定文本。

## Layer: Server / External System / 服务器与外部系统层

Good criteria / 合格标准：

- "`<read-only identity command>` returns `<expected identifier>`." / 只读身份命令返回预期标识。
- "`<read-only lookup command>` shows expected attributes `<attr A/B>`." / 只读查询命令显示预期属性。
- "`<read-only metadata command>` shows permissions and owner matching the platform record." / 只读元数据命令显示与平台记录一致的权限与属主。
- "The entity does not exist on non-target servers." / 非目标服务器上实体不存在。
- "Metadata file contains only `<metadata marker>` and no system-change commands." / 元数据文件只含约定标记，无系统变更命令。
- "System/service entities are unchanged." / 系统/服务实体未被改动。

## Layer: Audit & Safety / 审计与安全层

- "Every sensitive action required a verification code; the code was random and single-use." / 敏感操作需验证码；随机且一次性。
- "Test data was cleaned up; retained data has a documented reason." / 测试数据已清理；保留数据有说明。
- "No plaintext password appears in logs, responses, or evidence files." / 日志、响应、证据中无明文密码。

## Reviewer Assignment / 评审分工

| Layer | Primary reviewer | Secondary reviewer |
|-------|------------------|--------------------|
| Frontend | FE / UI | AC |
| Backend / API | BE | QA |
| Database | DBA | BE |
| Server / external | SA | QA |
| Business rule | PM | AC |
| Final pass | AC | all participating roles |

## Cross-Layer Same-Name Field / 跨层同名字段（先确认语义口径）

A field that appears in multiple layers under the same name may carry **different semantics** (e.g. a status flag meaning "activity" in the frontend but "not disabled" in the database). Before writing a cross-layer assertion like "frontend X == database X", the BE/PM must confirm the business definition of X in each layer. If semantics differ, write two layer-specific criteria instead of one equality criterion — otherwise the test produces a false failure and an unnecessary DEFECT loop.
同名字段在不同层可能承载**不同语义**（例如某状态标志在前端表示"活跃度"、在数据库表示"是否停用"）。在写"前端 X == 数据库 X"这类跨层断言前，BE/PM 必须先确认 X 在每层的业务定义。若语义不同，应写两条分层标准而非一条相等标准——否则会产生假失败与不必要的 DEFECT 闭环。

Real finding (v1.1.1 dry run): a criterion "frontend active == database active" failed because frontend `active` was a derived "logged in within 30 days" flag while database `active` meant "not disabled". Root cause was a mis-specified criterion, not a product defect; the fix was to correct the criterion, re-run, and close. 
真实发现（v1.1.1 演练）：标准"前端 active == 数据库 active"失败，因前端 active 是"30 天内登录过"的派生标志、数据库 active 表示"未停用"；根因是标准写错而非产品缺陷，修正标准并重跑后关闭。

## Common Pitfall / 常见陷阱

A criterion that describes *implementation* rather than *observable outcome* cannot be accepted by a non-implementer. Always write what the user/database/server shows, not what the code does.
描述**实现**而非**可观察结果**的标准，非实现者无法验收。永远写用户/数据库/服务器呈现什么，而不是代码做了什么。
