# Scenario Worksheet — <task-id> / 场景分析工作纸

## Identity Rule / 身份判定规则（如涉及实体聚合）

```
Entity / 实体: <...>
Key fields for SAME / 判定同一的关键字段: <A> + <B> + <C>
Rule / 规则: all key fields present and equal -> SAME
Incomplete or unequal -> SUSPECTED (warn only, no auto-merge / 只提示，不自动合并)
Consequence of SAME / 同一的后果: <merge / group / disable target>
Consequence of SUSPECTED / 疑似的后果: <warn / require human confirmation>
```

## Scenarios / 场景

### S01 — <title> / 标题
- Type / 类型: main | exception | boundary
- Preconditions / 前置条件: <...>
- Browser actions / 浏览器动作:
  1. <open page>
  2. <fill field>
  3. <click confirm>
- Expected frontend / 前端预期: <...>
- Expected backend/database / 后端预期: <...>
- Expected server/external / 服务器预期: <...>
- Cleanup / 清理: <...>
- Reviewer roles / 评审角色: <...>

### S02 — <title>
- Type / 类型:
- Preconditions / 前置条件:
- Browser actions / 浏览器动作:
  1.
- Expected frontend / 前端预期:
- Expected backend/database / 后端预期:
- Expected server/external / 服务器预期:
- Cleanup / 清理:
- Reviewer roles / 评审角色:

### S03 — <title>
- Type / 类型:
- Preconditions / 前置条件:
- Browser actions / 浏览器动作:
  1.
- Expected frontend / 前端预期:
- Expected backend/database / 后端预期:
- Expected server/external / 服务器预期:
- Cleanup / 清理:
- Reviewer roles / 评审角色:

<!-- Copy the block above for S04, S05, ... Cover:
     - Supplementary create for an existing entity (已有实体补充创建)
     - Missing required field (必填缺失)
     - Duplicate unique key (唯一键重复)
     - Multiple entries in one submission (多条录入)
     - Incomplete identity / suspected match (身份不全/疑似匹配)
     - Remote target unreachable (远端不可达)
-->

## Coverage Checklist / 覆盖检查
- [ ] Main scenario(s) / 主场景
- [ ] Exception scenarios / 异常场景
- [ ] Boundary scenarios / 边界场景
- [ ] Every scenario has three-layer expectations / 每个场景都有三层预期
- [ ] Every scenario has cleanup / 每个场景都有清理方案
