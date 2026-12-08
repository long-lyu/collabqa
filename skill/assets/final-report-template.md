# Acceptance Report — <task-id> / 验收报告

## 1. Scope / 范围
- Feature / 功能: <name>
- Version / 版本: <git commit / release>
- Date / 日期: <...>
- Team / 小组: <role:name, role:name, ...>
- Acceptance scope / 验收范围: <...>
- Out of scope / 不在范围: <...>

## 2. Scenario Results / 场景结果

| ID | Type | Scenario | Frontend | DB | Server | Result | Evidence |
|----|------|----------|----------|----|--------|--------|----------|
| S01 | main | | PASS | PASS | PASS | PASS | <paths> |
| S02 | exception | | | | | | |

## 3. Criteria Summary / 标准汇总
- Total / 总数: <n>  PASS: <n>  FAIL: <n>  BLOCKED: <n>

## 4. Issues / 问题

| ID | Severity | Root cause | Fix | Re-verified | Status |
|----|----------|-----------|-----|-------------|--------|

## 5. Iterations / 迭代
- Iteration 1: <issues, changes, scenarios re-run, result>
- Iteration 2: <...>

## 6. Evidence / 证据
- `evidence/<task-id>/` : <count> files
- Screenshots / 截图: <n>
- Database query output / 数据库查询输出: <n>
- Server command output / 服务器命令输出: <n>

## 7. Known Limitations / 已知限制
- <waivers and reasons, or "none">

## 8. Cleanup / 清理
- Test entities removed / 测试实体已删除: [ ]
- Retained data with reason / 保留数据及原因: <...>

## 9. Final Gate Check / 最终关卡检查
- [ ] All scenarios re-run in final regression / 全部场景已最终回归
- [ ] Three-party consistent / 三方一致
- [ ] No open P0/P1 / 无未关闭 P0/P1
- [ ] Evidence complete / 证据完整
- [ ] Cleanup done / 清理完成

## 10. Result / 判定
```
TASK: <task-id>
SCENARIOS: <passed>/<total>
ISSUES: P0 <n> open / P1 <n> open / P2 <n> waived / P3 <n> waived
THREE-PARTY: frontend PASS | database PASS | server PASS
RESULT: PASS | FAIL
```

## 11. Sign-off / 签收

| Role | Name | Scope reviewed | Result | Timestamp |
|------|------|----------------|--------|-----------|
| QA | | scenarios & execution | | |
| FE | | frontend | | |
| BE | | backend | | |
| DBA | | database | | |
| SA | | server | | |
| PM | | business rules | | |
| AC | | final pass/fail | | |
