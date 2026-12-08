# Interaction Log — <task-id> / 角色交互日志

> Copy this file to `evidence/<task-id>/interaction-log.md` before Phase 3. Append every message; never overwrite history.
> Phase 3 前把本文件复制为 `evidence/<task-id>/interaction-log.md`。追加每条消息，不覆盖历史。

## 0. Task / 任务
- Feature / 功能: <...>
- Driver / 操作人: <role code, e.g. QA>
- AC / 验收: <role code>
- Checker roles / 核验角色: <e.g. FE, BE, DBA, SA, UI, PM>
- Criteria sheet / 验收标准表: `assets/acceptance-sheet.md` (filled) / 已填写版本

---

## Rounds / 交互轮次

Repeat the block below for **every browser action**. Append a new block for a re-run; keep the old one.
**每个浏览器动作**重复下列区块。重跑时追加新区块，保留旧区块。

### Round <n> — <scenario>/<step> — <HH:MM>

**Browser action / 浏览器动作**
- Step / 步骤: <S01 / step 3>
- Action / 动作: <verbatim what the driver clicked/typed/confirmed>
- Screenshot / 截图: `evidence/<task-id>/<...>.png`

**Handoff / 移交请求**

| id | from | to | action | check | where | expect (criterion) | evidence_to |
|----|------|----|--------|-------|-------|--------------------|-------------|
| H-.. | QA | BE,DBA | <...> | <...> | <...> | C-.. | <path> |

**Reports / 核验反馈**

| id | handoff | from | observed (raw) | evidence | match | criterion | note |
|----|---------|------|----------------|----------|-------|-----------|------|
| R-.. | H-.. | BE | <...> | <path> | match/mismatch/unclear | C-.. | <...> |
| R-.. | H-.. | DBA | <...> | <path> | match/mismatch/unclear | C-.. | <...> |

**Clarify / 追问** (delete section if none / 无则删除本节)

| id | to | question | reply (Report id) |
|----|----|----------|-------------------|
| C-.. | <role> | <...> | R-.. |

**Verdict / 判定**

| id | reports | frontend | triad (FE/BE/DBA/SA) | decision | reason | next |
|----|---------|----------|----------------------|----------|--------|------|
| V-.. | R-.., R-.. | <...> | pass/pass/pass/pass | pass/fail | <criteria-based> | next-step / open-issue:<id> |

---

## Failure → Repair Loop / 失败→修复闭环

> For every `fail` Verdict, append the DEFECT (verifier → owner) and FIX-REPORT (owner → verifier) messages here, then start a new Round above. Never skip the DEFECT message.
> 每个 `fail` Verdict 都在此追加 DEFECT（验证→责任）与 FIX-REPORT（责任→验证）消息，然后在上方开启新一轮。不得跳过 DEFECT 消息。

**DEFECT (fail notification / 失败通知)**

| id | issue | from | to | verdict | symptom | expected | evidence | reproduce | scope | severity |
|----|-------|------|----|---------|---------|----------|----------|-----------|-------|----------|
| D-.. | I-.. | AC/QA | <owner role> | V-.. | <...> | C-.. | <paths + R ids> | <...> | S..,S.. | P? |

**FIX-REPORT (repair feedback / 修复反馈)**

| id | defect | from | root cause | fix | restart note | rerun requested | evidence |
|----|--------|------|------------|-----|--------------|-----------------|----------|
| FR-.. | D-.. | <owner role> | <...> | <...> | <...> | S../step.. | <path> |

**Re-run round / 重跑轮**: Round <n+1> above → new Verdict `V-..` → status below.

## Issue Links / 关联问题

| Verdict | Issue id / 问题编号 | Owner role / 负责角色 | DEFECT / FIX-REPORT | Re-run round / 重跑轮次 | Status |
|---------|--------------------|----------------------|---------------------|------------------------|--------|
| V-.. | I-.. | <role> | D-.. / FR-.. | Round <n+1> | open/fixed/verified/waived |

---

## Sign-off / 签收

- AC confirms every step reached a Verdict / 验收确认每一步均有判定: [ ]
- No open P0/P1 / 无未关闭 P0/P1: [ ]
- Interaction log archived in final report / 交互日志已归档进最终报告: [ ]
