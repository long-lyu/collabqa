# Publishing to GitHub / 发布到 GitHub

This repo is ready to publish. GitHub publishing needs a username and a
Personal Access Token (PAT) because this machine has no `gh` CLI, SSH key, or
stored credentials.

## One-time prep on this machine / 一次性准备

1. Create a PAT at GitHub → Settings → Developer settings → Personal access
   tokens → Tokens (classic). Scope needed: `repo` (public repo is fine).
2. Tell the assistant your **GitHub username** and the **PAT**. It will not be
   written to any file in this repo; it is used only for the push.

## What the assistant will do / 助手会做什么

```bash
cd collabqa-opensource
git init
git add .
git commit -m "CollabQA v1.2.0: skill + agent team + agent config"
git branch -M main
git remote add origin https://<USERNAME>:<PAT>@github.com/<USERNAME>/collabqa.git
git push -u origin main
```

After the push, replace the URL with the clean form and remove the PAT from the
remote config:

```bash
git remote set-url origin https://github.com/<USERNAME>/collabqa.git
```

## Repo contents to publish / 发布内容

- `skill/` — CollabQA skill v1.2.0 (MIT)
- `agent/AGENTS.md` — tool-agnostic agent config
- `expert/` — WorkBuddy Team expert package (1 CO + 8 roles, avatars, skill)
- `dist/` — `collabqa.zip`, `collabqa-team.zip`
- `docs/` — quick start, publish guide, cover image
- `README.md`, `CONTRIBUTING.md`, `LICENSE`, `.gitignore`

## Note / 说明

The `evidence/` directory is git-ignored — real test evidence (which may contain
sensitive data) is never published. Only the methodology and templates ship.
