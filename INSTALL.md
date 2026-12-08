# CollabQA 安装指南（给朋友看 / For Friends）

这份文档告诉你怎么把 CollabQA 装进 WorkBuddy，然后真正用起来。全程点点点，不需要写代码。

This guide shows how to install CollabQA into WorkBuddy and start using it. No coding required.

---

## 先下载 / Download first

打开 GitHub 仓库：https://github.com/long-lyu/collabqa

点绿色 **Code** 按钮 → **Download ZIP** → 解压到一个好找的文件夹（比如桌面）。

解压后你会看到 `dist/` 文件夹，里面有两个 zip：

| 文件 | 装什么 |
|------|--------|
| `collabqa.zip` | **Skill**（方法论 + 模板 + 脚本） |
| `collabqa-team.zip` | **WorkBuddy 专家团**（1 主持人 + 8 角色） |

---

## 路线 1：安装 Skill（1 分钟，推荐先装这个）

1. 打开 WorkBuddy，看**左边菜单栏**
2. 点 **「专家·技能·连接器」**
3. 上方切到 **「技能」** 页签
4. 点右上角 **「添加技能」** → 选 **「上传技能」**
5. 弹出的窗口里点 **「选择文件」** → 找到你解压的 `dist/collabqa.zip` → 点「打开」
6. 等几秒，提示 **安装成功**
7. 点 **「已安装」** 页签，确认列表里出现了 **CollabQA**

**怎么用**：新开一个对话，直接说：

> 按 CollabQA 流程验收我的新功能：先定方案和验收标准，再用浏览器逐步真实操作，各角色分工核验并逐条判定。

---

## 路线 2：拿到专家团（二选一）

### 方式 A：让作者发分享链接（最快）

1. 作者（long-lyu）在 WorkBuddy 里：左侧 **「专家·技能·连接器」** → **「专家」** 页签
2. 点右上角 **「我的专家」**
3. 找到 **CollabQA 验收团** → 点卡片上的 **「…」** 三个点 → **「分享」**
4. 复制链接发给你
5. 你点开链接 → 自动召唤这个专家团的副本，直接就能用

### 方式 B：自己导入专家包

1. 解压后的 `expert/` 文件夹就是专家包（内含 `plugin.json`、9 个角色定义、头像、内嵌 Skill）
2. 在 WorkBuddy 专家中心点 **「我的专家」** → **「创建专家」**，把提示词改成：

> 创建一个名为 CollabQA 验收团的专家团，团长是流程主持人（CO），团员是测试工程师、前端工程师、后端工程师、数据库管理员、服务器架构师、产品经理、验收工程师、UI 工程师。按 GitHub 仓库 long-lyu/collabqa 的 AGENTS.md 里的消息协议和触发矩阵协作。

3. 创建完成后在「我的专家」里召唤即可

> 说明：方式 B 是手动重建，方式 A 是直接拿到作者调好的副本，推荐用 A。

---

## 路线 3：其他 Agent 工具（Claude Code / Cursor / Cline / Codex）

不需要安装，直接复制单文件配置：

1. 从仓库里取 `agent/AGENTS.md`
2. 把它放到你的项目根目录（或你的 Agent 工具配置目录）
3. 在对话里说"按 AGENTS.md 里的 CollabQA 流程测试"

这个文件包含完整的角色定义、权限边界、消息协议和触发矩阵，跨工具通用。

---

## 验证装好了没

在 WorkBuddy 新开一个对话，输入：

> 按 CollabQA 流程验收：先列出你会组建哪些角色，以及每个动作后的 Handoff → Report → Verdict 消息轮。

如果对方回出一串角色名和消息协议说明，说明装对了。

---

## 常见问题 / FAQ

**Q：装完 Skill 后在对话里没反应？**
A：到「已安装」页签确认 Skill 是**启用**状态（不是关闭）。关闭状态的 Skill 不会被调用。

**Q：专家团消耗积分高吗？**
A：专家团会并行调用多个角色，积分消耗通常是单个专家的 3–5 倍。复杂任务跑之前先看看余额。

**Q：需要 Playwright 吗？**
A：Skill 里做浏览器自动仿真需要 Playwright + Chromium。装 Skill 本身不会自动装浏览器，首次用到浏览器验证时按报错提示安装即可：
```
python -m pip install playwright
python -m playwright install chromium
```

**Q：可以在手机 App 上用吗？**
A：专家团和 Skill 主要在桌面端配置和使用。手机端可以连接电脑远程调用。

---

## 来源与许可

- GitHub: https://github.com/long-lyu/collabqa
- 许可: MIT（可自由使用、修改、分发）
- 版本: v1.2.0
