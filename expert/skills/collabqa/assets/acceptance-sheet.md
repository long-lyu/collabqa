# Acceptance Sheet — <task-id> / 验收标准表

Fill one row per criterion. Every row must be pass/fail measurable.
每条标准一行，必须可判定通过/失败。

| ID | Scenario | Layer | Assertion / 断言（可度量） | Evidence path / 证据路径 | Reviewer | Result |
|----|----------|-------|---------------------------|--------------------------|----------|--------|
| AC-S01-01 | S01 | frontend | <e.g. search returns exactly 1 card> | evidence/<task-id>/S01_result.png | FE | PASS/FAIL |
| AC-S01-02 | S01 | database | <e.g. exactly 1 row where name=X> | evidence/<task-id>/S01_db.txt | DBA | PASS/FAIL |
| AC-S01-03 | S01 | server | <e.g. id -u X returns 1017> | evidence/<task-id>/S01_server.txt | SA | PASS/FAIL |
| AC-S02-01 | S02 | frontend | | | | |
| AC-S02-02 | S02 | database | | | | |
| AC-S02-03 | S02 | server | | | | |
| AC-S0?-01 | | audit | <no plaintext password in logs> | | AC | |

## Layer legends / 层级说明
- `frontend` — what the user sees in the browser / 浏览器呈现
- `database` — backend records, logs, schema / 后端记录、日志、表结构
- `server` — system/external state / 服务器或外部系统状态
- `audit` — verification codes, logs, cleanup / 验证码、日志、清理

## Review gate / 评审关卡
- [ ] PM reviewed business-rule criteria / 产品评审业务规则标准
- [ ] BE/DBA reviewed data criteria / 后端与 DBA 评审数据标准
- [ ] SA reviewed system criteria / 架构师评审系统标准
- [ ] AC confirmed every criterion is testable / 验收工程师确认每条标准可测

## Summary / 汇总
- Total criteria / 标准总数: <n>
- PASS: <n>  FAIL: <n>  BLOCKED: <n>
- Overall / 总体: PASS | FAIL
