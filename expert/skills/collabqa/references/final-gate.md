# Final Gate / 最终通过标准

## Purpose / 目的

Define exactly when a test task may be declared complete. "It works on my machine" is not a gate.
明确测试任务何时可以宣布完成。"我机器上能用"不是通过标准。

## Hard Requirements / 硬性条件

All must be true / 必须全部满足：

1. **All scenarios re-run** — Every scenario from Phase 1 has been executed in the final regression, not only the ones that failed earlier.
   **全部场景已重跑** — 最终回归执行了第一阶段列出的所有场景，而非仅此前失败的。
2. **Three-party consistent** — For every scenario, frontend, backend/database, and server/external state all match the acceptance sheet.
   **三方一致** — 每个场景的前端、后端/数据库、服务器/外部状态均符合验收标准。
3. **No open P0/P1** — All P0 and P1 issues are `verified`. P2/P3 waivers are written and approved.
   **无未关闭的 P0/P1** — 全部 P0/P1 问题状态为"已验证"；P2/P3 豁免已书面批准。
4. **Evidence complete** — Each criterion has a linked screenshot, query output, or command output.
   **证据完整** — 每条标准都有对应的截图、查询输出或命令输出。
5. **Cleanup done** — Test entities removed or explicitly retained with reason; no pollution of production data.
   **清理完成** — 测试实体已删除或明确说明保留原因；未污染生产数据。
6. **Report signed** — The final report is filled and signed by participating roles, with Acceptance Engineer as the final signer.
   **报告已签收** — 最终报告填写完整，由参与角色签收，验收工程师最后签收。

## Pass/Fail Declaration / 通过判定

```
TASK: <task-id>
SCENARIOS: <passed>/<total>
ISSUES: P0 <n> open / P1 <n> open / P2 <n> waived / P3 <n> waived
THREE-PARTY: frontend PASS | database PASS | server PASS
EVIDENCE: <count> files in evidence/<task-id>/
RESULT: PASS | FAIL
SIGNED BY: <role:name:timestamp> ...
```

Any `FAIL` in any layer means the task is **not** passed. Do not declare partial success as a pass.
任一层出现失败即任务**未通过**。不得把部分成功宣布为通过。

## Reusable Output Template / 复用输出模板

Copy this structure for every completed task / 每个完成的任务复制此结构：

```markdown
# Acceptance Report — <task-id>

## 1. Scope / 范围
- Feature / 功能: <name>
- Version / 版本: <git commit / release>
- Date / 日期: <...>
- Team / 小组: <role:name list>

## 2. Scenario Results / 场景结果
| ID | Type | Scenario | Frontend | DB | Server | Result |
|----|------|----------|----------|----|--------|--------|
| S01 | main | ... | PASS | PASS | PASS | PASS |

## 3. Issues / 问题
| ID | Severity | Root cause | Fix | Re-verified | Status |
|----|----------|-----------|-----|-------------|--------|

## 4. Iterations / 迭代
- Iteration 1: <issues, changes, scenarios re-run, result>

## 5. Evidence / 证据
- evidence/<task-id>/ : <count> files

## 6. Known Limitations / 已知限制
- <waivers and reasons>

## 7. Sign-off / 签收
| Role | Name | Result | Timestamp |
|------|------|--------|-----------|
| QA | ... | ... | ... |
| AC | ... | ... | ... |
```

## Archive / 归档

After sign-off, freeze `evidence/<task-id>/` as immutable. Future changes start a new task id and a new report. This keeps the history auditable and reusable.
签收后，将 `evidence/<task-id>/` 冻结为不可变。后续变更使用新任务 ID 和新报告，保持历史可审计、可复用。
