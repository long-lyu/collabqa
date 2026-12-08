# CollabQA — Collaborative Acceptance Testing Skill & Agent Team

**多角色协作验收方法论 · Skill · 智能体专家团**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.2.0-blue.svg)](skill/CHANGELOG.md)

**Repository**: https://github.com/long-lyu/collabqa

CollabQA turns ad-hoc testing into a repeatable, auditable, multi-role acceptance
process. It is **methodology-first and feature-agnostic** — no product, page, API
or database schema is hard-coded. Fill in the bundled worksheets for your task and
get a self-contained evidence trail under `evidence/<task-id>/`.

CollabQA 把零散测试变成可复用、可审计、多角色协作的验收流程，**方法论优先、不绑定任何具体功能**。

---

## What's in this repo / 仓库内容

| Path | What it is | Who it's for |
|------|------------|--------------|
| `skill/` | The CollabQA skill (v1.2.0): workflow, roles, message protocol, browser automation, templates, scripts | Any agent/IDE that supports skills |
| `agent/AGENTS.md` | Single-file, tool-agnostic agent config — roles, permission boundaries, message protocol, workflow | Claude Code / Cursor / Cline / Windsurf / Codex / any LLM agent |
| `expert/` | WorkBuddy **Team expert package**: 1 CO coordinator + 8 role agents, skill bundled, avatars included | WorkBuddy users (Expert Center) |
| `dist/` | Ready-to-install zips: `collabqa.zip` (skill), `collabqa-team.zip` (expert) | Everyone |
| `docs/` | Quick start and install guides | Everyone |

---

## Core ideas / 核心理念

1. **Plan & criteria first** — main / exception / boundary scenarios, measurable pass/fail criteria.
2. **Real browser, not GET** — frontend verification must drive a real browser (click/type/confirm) and capture console errors. An API GET cannot prove the frontend captured a user action.
3. **Message-driven collaboration** — after every browser action: `Handoff → Report(s) → Clarify (if needed) → Verdict`. No step is done without a Verdict.
4. **Three-party cross-check** — frontend / backend+database / server evidence must agree.
5. **Fail → notify → re-run** — `Verdict(fail)` → `DEFECT` (to the role chosen by root-cause layer) → `FIX-REPORT` (confirmed root cause) → fresh verification round. Re-run must pass to close.
6. **CO coordinator** — a dedicated role decomposes tasks, dispatches subtasks, chases progress and escalates blockers; it does not make verdicts (that's AC).
7. **Evidence first** — every claim cites a screenshot / DOM snapshot / log path.

---

## Quick start / 快速开始

### Option A — WorkBuddy (easiest)

1. Download `dist/collabqa-team.zip`.
2. Extract into your WorkBuddy expert directory:
   `~/.workbuddy/plugins/marketplaces/my-experts/plugins/collabqa-team/`
3. Register it so it appears in the Expert Center:
   ```bash
   python <expert-manager>/scripts/register_expert.py <path-to-collabqa-team>
   ```
4. In WorkBuddy, select the expert **CollabQA 协作验收团** and ask:
   > 按 CollabQA 流程验收我的新功能。

### Option B — Any agent tool (Claude Code / Cursor / Cline / …)

1. Copy `agent/AGENTS.md` into your project root (or paste it into the system prompt).
2. Copy `skill/` into your skills directory (if your tool supports skills).
3. Give the agent a task:
   > Run CollabQA acceptance for `<feature>`. Target URL `<url>`. Follow AGENTS.md.

### Option C — Just the methodology

Read `skill/SKILL.md` and the `skill/references/` docs; copy the templates in
`skill/assets/` into your own `evidence/<task-id>/` directory.

See [`docs/QUICKSTART.md`](docs/QUICKSTART.md) for a full walkthrough.

---

## Install browser automation / 浏览器自动化依赖

The browser probe uses Playwright. Install once:

```bash
python -m pip install playwright
python -m playwright install chromium
```

Then run the probe (read-only, config-driven):

```bash
python skill/scripts/browser_probe.py --demo
python skill/scripts/browser_probe.py --config evidence/<task-id>/browser-config.json --evidence-dir evidence/<task-id>/
```

---

## License / 许可证

[MIT](LICENSE) — free for personal and commercial use. Please keep the license
header when redistributing.

---

## Contributing / 贡献

See [CONTRIBUTING.md](CONTRIBUTING.md). Versioning follows SemVer; changes are
recorded in [`skill/CHANGELOG.md`](skill/CHANGELOG.md).
