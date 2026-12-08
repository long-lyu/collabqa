# Issue Logging & Iteration / 问题记录与迭代

## Purpose / 目的

Make every defect reproducible, attributable, fixable, and verifiably closed. Iteration is append-only: history is evidence, not clutter.
让每个缺陷可复现、可归因、可修复、可验证关闭。迭代只追加：历史是证据，不是噪音。

## Issue Record / 问题记录

Use `assets/issue-log-template.md`. Fields / 字段：

| Field | Description |
|-------|-------------|
| ID | `I-<number>`, stable across iterations |
| Found in | Scenario ID and phase / 发现于哪个场景、哪个阶段 |
| Severity | P0 / P1 / P2 / P3 (see below) |
| Role | Who found it / 发现角色 |
| Symptom | Observable wrong behavior, with evidence / 可观察的错误行为及证据 |
| Expected | Which acceptance criterion was violated / 违反了哪条验收标准 |
| Scope | Which other scenarios may share the root cause / 哪些其他场景可能同根因 |
| Root cause | Confirmed cause, not a guess / 确认的根因，非猜测 |
| Owner role | Role responsible for the fix / 负责修复的角色 |
| Fix | What changed / 改了什么 |
| Re-verified scenarios | Exact scenario IDs re-run / 重新执行的场景 ID |
| Status | open / fixed / verified / waived |
| Iteration | Which iteration entry this belongs to / 属于哪次迭代 |

## Severity / 严重级别

- **P0** — Data loss, system/service entity damage, security breach, or unrecoverable state. Must stop all acceptance immediately.
  数据丢失、系统/服务实体损坏、安全漏洞、不可恢复状态。必须立即停止全部验收。
- **P1** — Core user flow blocked; no workaround. Must fix before sign-off.
  核心流程受阻、无绕行方案。签收前必须修复。
- **P2** — Partial defect with a workaround; fix before release or explicitly waive.
  部分缺陷、有绕行方案。上线前修复或明确豁免。
- **P3** — Cosmetic or wording issue; may be deferred with PM approval.
  展示或文案问题；经产品同意可延期。

## Iteration Loop / 迭代环

```
Discover -> Record -> Root cause -> Fix (one at a time)
        -> Re-run affected scenarios -> Append iteration entry -> Next issue
```

Rules / 规则：

1. Fix **one issue at a time**. Multiple simultaneous fixes make causality unclear.
   一次只修一个问题。同时修多个会导致因果不清。
2. Re-run the failed scenario **plus every scenario sharing the same code path or data path**.
   重跑失败场景，**以及**所有共享同一代码路径或数据路径的场景。
3. For backend changes, restart the service and verify the new code is actually loaded before re-testing in the browser.
   后端改动后重启服务，确认新代码已加载，再进行浏览器复测。
4. For frontend changes, bump the static asset version and confirm the browser loaded the new script.
   前端改动后更新静态资源版本，确认浏览器加载了新脚本。
5. Append a new iteration entry; never rewrite the previous record.
   追加新的迭代条目；不改写历史记录。

## Iteration Entry Template / 迭代条目模板

```
Iteration: <n>
Date/time: <...>
Issues addressed: <I-01, I-03>
Changes made: <files/modules, brief>
Scenarios re-run: <S01, S02, S05, S06>
Result: <pass/fail per scenario>
Evidence: <paths>
Roles involved: <codes>
```

## Regression Scope Rule / 回归范围规则

A fix to a shared rule (identity matching, validation, persistence, dispatch) is a **shared-code-path** change. It requires re-running **all** scenarios that exercise that rule, not only the one that exposed the bug.
对共享规则（身份匹配、校验、持久化、分发）的修改属于**共享代码路径**变更，必须重跑所有触达该规则的场景，而非仅重跑暴露问题的那个。

This rule prevents a common failure mode: a fix to one scenario silently breaks another scenario that depends on the same shared rule, simply because re-testing was too narrow.
此规则用于防止一种常见失效模式：某个场景的修复悄悄破坏了依赖同一共享规则的另一场景，原因只是回归范围过窄。

## Waiver / 豁免

A waiver is allowed only for P2/P3, must be written, and must state: reason, impact, owner, and planned resolution. PM and AC both approve. P0/P1 are never waived.
仅 P2/P3 可豁免，且必须书面写明：原因、影响、责任人、计划解决时间。产品与验收双方批准。P0/P1 不得豁免。
