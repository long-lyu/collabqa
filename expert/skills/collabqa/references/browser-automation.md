# Browser Automation for Frontend Verification / 前端验证的浏览器自动仿真

## Purpose / 目的

Frontend verification in CollabQA must observe **what the user actually does and what the UI actually does in response** — not merely what an API returned. A GET/HTTP check can confirm backend data, but it cannot confirm that a click fired, an input was captured, a validation ran, a dialog opened in the right order, or a JS error silently broke the flow.
CollabQA 的前端验证必须观察**用户实际做了什么、UI 实际如何响应**——而不只是接口返回了什么。GET/HTTP 检查能确认后端数据，但无法确认点击是否触发、输入是否被捕捉、校验是否执行、弹窗是否按顺序出现、或 JS 报错是否让操作悄悄失效。

**Rule / 规则**: Any acceptance criterion at the **frontend layer** (C-* with Layer=frontend) must be verified through a real browser via `scripts/browser_probe.py` or an equivalent browser automation tool. HTTP GET may only be used as an **auxiliary** cross-check of the backend data source, never as the sole evidence for a frontend action.
**规则**：任何**前端层**验收标准（Layer=frontend 的 C-*）必须通过 `scripts/browser_probe.py` 或等价浏览器自动化工具核验。HTTP GET 只能作为后端数据源的**辅助**核对，绝不能作为前端动作的唯一证据。

## Why GET is insufficient / 为什么 GET 不够

| Frontend behavior / 前端行为 | GET can see? / GET 能否看到 | Browser automation / 浏览器自动化 |
|------------------------------|------------------------------|-----------------------------------|
| Field values rendered / 字段值渲染 | partial (via data source) / 部分（经数据源） | yes — actual DOM text / 是，实际 DOM 文本 |
| Click actually triggers an event / 点击真的触发事件 | no / 否 | yes / 是 |
| Input captured & form validation / 输入捕捉与表单校验 | no / 否 | yes / 是 |
| Dialog / toast order / 弹窗与提示顺序 | no / 否 | yes / 是 |
| Disabled / occupied state / 置灰与占用态 | no / 否 | yes / 是 |
| JS runtime errors / JS 运行时错误 | no / 否 | yes — console/pageerror captured / 是，捕获 console/pageerror |
| Duplicate cards after refresh / 刷新后重复卡片 | no / 否 | yes / 是 |

## Setup / 环境准备

```bash
python -m pip install playwright
python -m playwright install chromium
```

Verify / 验证：`python scripts/browser_probe.py --demo` prints a sample config (works even before install).

## Workflow / 用法

1. **Write the config** — build `evidence/<task-id>/browser-config.json` from `--demo`. Map each frontend step to a browser action: `goto` / `fill` / `click` / `select` / `wait` / `assert_visible` / `assert_text` / `count` / `screenshot` / `dom_text`.
   写配置——基于 `--demo` 生成浏览器配置，把每个前端步骤映射为浏览器动作。
2. **Run the probe** — `python scripts/browser_probe.py --config <cfg> --evidence-dir evidence/<task-id>/`. It drives a real headless Chromium, takes screenshots, and captures console/page errors at every step.
   运行探针——驱动真实无头 Chromium，逐步截图并捕获 console/pageerror。
3. **Read the result** — `evidence/<task-id>/browser_result.json` lists pass/fail per step plus page errors. A step that "did nothing" usually shows up as a `pageerror` or a failed `assert_visible`.
   读结果——JSON 列出每步通过/失败与页面错误；"点了没反应"通常表现为 pageerror 或 assert_visible 失败。
4. **Feed the Reports** — the probe output becomes the **FE Report** (`R-*-FE`) in the interaction log, attached as evidence to the Phase 3.5 Handoff for that action.
   反馈入链——探针输出作为交互日志中的 **FE Report**，作为该动作 Handoff 的证据。

## Config actions / 动作清单

| action | required fields | description / 说明 |
|--------|-----------------|--------------------|
| `goto` | `url` | Navigate / 打开页面 |
| `set_hash` | `value` (optional `settle_ms`) | Set `location.hash` to drive SPA hash routing / 设置 hash 触发 SPA 路由 |
| `run_js` | `script` | Evaluate a script in the page (escape hatch for JS-driven UI) / 页内执行脚本 |
| `fill` | `selector`, `value` | Type into a field / 输入 |
| `click` | `selector` | Click a button/link / 点击 |
| `select` | `selector`, `value` | Select an option / 下拉选择 |
| `check` | `selector`, optional `value` | Check/uncheck / 勾选 |
| `press` | `selector`, `key` | Press a key / 按键 |
| `wait` | `selector`, optional `state`,`timeout` | Wait for element / 等待元素 |
| `assert_visible` | `selector` | Assert element visible / 断言可见 |
| `assert_not_visible` | `selector` | Assert element absent/hidden / 断言不可见 |
| `assert_text` | `selector`, `contains` | Assert text contains / 断言文本包含 |
| `count` | `selector`, `expect` | Assert element count / 断言数量 |
| `dom_text` | `selector`, optional `name` | Save DOM text to file / 保存 DOM 文本 |
| `screenshot` | `name` | Save screenshot / 截图 |

Selectors use Playwright syntax, e.g. `#id`, `.class`, `button:has-text('<label>')`, `.card:has-text('<value>')`. 选择器用 Playwright 语法。

## Safety / 安全

- The probe performs only actions declared in the config, through the real UI — it never writes to a database or calls a mutating API directly.
  探针只执行配置中声明的动作、且只通过真实 UI——绝不直接写库或调写接口。
- It captures console errors and uncaught exceptions on every step; silent JS failures are a first-class failure signal, not noise.
  每步捕获 console 错误与未捕获异常；静默 JS 失败是一等失败信号，不是噪音。
- For login credentials, put them in the config at runtime (not committed to evidence). Treat evidence files as sensitive when they contain captured form values.
  登录凭据在运行时写入配置（不提交进 evidence）。证据文件若含表单值应视为敏感。

## Relationship to the protocol / 与协议的关系

The frontend layer of the trigger matrix (`visual`/`read`/`validation`/`create` etc.) always names FE/UI as required checkers. Their Report (`R-*-FE`) must be backed by browser_probe output. An HTTP GET of the data source may accompany it as an auxiliary DB/API cross-check but cannot replace it.
触发矩阵中的前端层（visual/read/validation/create 等）始终要求 FE/UI 参与核验，其 Report（`R-*-FE`）必须由 browser_probe 输出支撑。数据源的 HTTP GET 可作为 API/DB 辅助核对伴随，但不能替代它。
