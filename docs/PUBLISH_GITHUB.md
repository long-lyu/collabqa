# GitHub Repository / GitHub 仓库

**Published**: https://github.com/long-lyu/collabqa (public, MIT, branch `main`)

已发布到公开仓库，朋友可直接克隆或下载 zip 使用。

## For friends / 给朋友的使用方式

**Option A — download zip / 下载压缩包（最简单）**

1. Open https://github.com/long-lyu/collabqa
2. Click the green **Code** button → **Download ZIP**
3. Unzip → read `README.md` and `docs/QUICKSTART.md`

**Option B — clone / 克隆**

```bash
git clone https://github.com/long-lyu/collabqa.git
cd collabqa
```

Then use `dist/collabqa.zip` (skill), `dist/collabqa-team.zip` (WorkBuddy expert
team), or `agent/AGENTS.md` (tool-agnostic agent config).

## Repo contents / 仓库内容

- `skill/` — CollabQA skill v1.2.0 (MIT)
- `agent/AGENTS.md` — tool-agnostic agent config
- `expert/` — WorkBuddy Team expert package (1 CO + 8 roles, avatars, skill)
- `dist/` — `collabqa.zip`, `collabqa-team.zip`
- `docs/` — quick start, cover image
- `README.md`, `CONTRIBUTING.md`, `LICENSE`, `.gitignore`

## Security note / 安全说明

The Personal Access Token used for the initial push was never written to any
file or to the git remote config — `git remote -v` shows only the clean HTTPS
URL. The owner may revoke that PAT at GitHub → Settings → Developer settings →
Personal access tokens → Tokens (classic) → Delete.

发布所用的个人访问令牌未写入任何文件，也未写入 git remote 配置，`git remote -v`
只保留干净的 HTTPS 地址。可在 GitHub 设置页删除该令牌。

`evidence/` is git-ignored — real test evidence (which may contain sensitive
data) is never published. Only methodology and templates ship.
