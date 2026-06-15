# GitHub 发布指南 · GitHub Setup Guide

> 本文档说明如何把 `dabing-perspective` 推送到 GitHub 并完成发布配置。

---

## 📋 前置准备

- ✅ 一个 GitHub 账号
- ✅ Git 已安装并配置（[下载 Git](https://git-scm.com/downloads)）
- ✅ 本仓库位于：`f:\大冰\文字稿\dabing-perspective\`

---

## 🚀 快速发布（3 步）

### 步骤 1: 在 GitHub 上创建仓库

1. 打开 https://github.com/new
2. 填写：
   - **Repository name**: `dabing-perspective`
   - **Description**: `大冰思维框架 — 基于200+篇直播连麦文字稿提炼的 AI Agent Skill`
   - **Visibility**: `Public`（公开）或 `Private`（私有）
   - ⚠️ **不要**勾选 "Add a README file"（我们已经有了）
   - ⚠️ **不要**勾选 "Add .gitignore"（我们已经有了）
   - ⚠️ **不要**选择 License（我们已经有了 MIT）
3. 点击 "Create repository"
4. 复制仓库 URL（形如 `https://github.com/你的用户名/dabing-perspective.git`）

### 步骤 2: 初始化并推送

打开 PowerShell，进入项目目录：

```powershell
cd 'f:\大冰\文字稿\dabing-perspective'

# 初始化 Git 仓库
git init

# 配置用户信息（如果还没配置过）
git config user.name "你的名字"
git config user.email "你的邮箱@example.com"

# 添加所有文件
git add .

# 首次提交
git commit -m "feat: initial release v2.0.0

- 8 个核心心智模型
- 15 条决策启发式
- 完整表达DNA（短句炸弹/方法论/识人术）
- 失败模式处理表 + 危机干预
- Darwin 9 维度评估: 80.4/100"

# 关联远程仓库
git remote add origin https://github.com/你的用户名/dabing-perspective.git

# 推送到 main 分支
git branch -M main
git push -u origin main
```

### 步骤 3: 配置 GitHub 仓库设置

#### 3.1 添加 Topics（标签）

在仓库主页 → ⚙️ 旁边的 "About" 区域 → 点击齿轮 → 添加：
- `ai`
- `agent`
- `skill`
- `claude`
- `cursor`
- `chinese`
- `thinking-framework`
- `prompt-engineering`

#### 3.2 启用 Issues

仓库 → Settings → General → Features → ✅ Issues

#### 3.3 启用 Discussions（推荐）

仓库 → Settings → General → Features → ✅ Discussions

#### 3.4 配置 GitHub Pages（可选 - 发布评估报告）

1. Settings → Pages
2. Source: Deploy from a branch
3. Branch: `main` / `docs`
4. （需要先在 docs/ 中创建 index.html）

#### 3.5 添加仓库描述和链接

在 About 区域：
- **Description**: `基于大冰直播连麦的 AI 思维框架 Skill，含8个心智模型、15条决策启发式、危机干预护栏`
- **Website**: （如果有的话）

---

## 🏷️ 创建首个 Release

1. 进入仓库主页
2. 右侧栏 → "Releases" → "Create a new release"
3. 填写：
   - **Tag**: `v2.0.0`
   - **Release title**: `v2.0.0 - 首次正式开源`
   - **Description**:

```markdown
## 🎉 首次正式开源

### 核心内容
- 8 个核心心智模型（极端现实主义、悲观主义行动哲学、权力关系透镜、能力边界意识等）
- 15 条决策启发式（生存/婚恋/心理全覆盖）
- 完整表达 DNA（短句炸弹 + 方法论语术 + 识人术）
- 失败模式处理表 + 危机干预护栏
- Darwin 9 维度评估：80.4/100

### 文件结构
- `SKILL.md` - 核心 Skill 文件
- `docs/` - 5 篇详细文档
- `examples/` - 7 个完整对话示例 + 10 个测试 prompt
- `references/research/` - 调研过程文档
- `scripts/` - 验证脚本

### 安装
详见 README.md

### 致谢
大冰（提供一手语料） + 花叔（创建者） + 所有贡献者

引用大冰：「**好好长大。**」
```

4. 点击 "Publish release"

---

## 🤖 启用 GitHub Actions

推送到 GitHub 后，CI 会自动跑：

1. **validate-skill.yml** - 检查必需文件、frontmatter、敏感内容
2. **darwin-auto-eval.yml** - 跑 Darwin 9 维度评估
3. **welcome.yml** - 给新贡献者发欢迎消息

第一次推送后，到 Actions 标签页查看运行情况。

---

## 🛡️ 启用安全功能

### 启用 Dependabot（可选）

仓库 → Settings → Code security and analysis → 启用：
- Dependency graph
- Dependabot alerts
- Dependabot security updates

### 启用 Secret Scanning

同上位置 → 启用 Secret scanning

### 启用 Private Vulnerability Reporting

同上位置 → 启用 Private vulnerability reporting

详见 [SECURITY.md](./SECURITY.md)

---

## 📣 推广建议

### 立即可做

1. **提交到 awesome lists**
   - [awesome-claude-skills](https://github.com/)
   - [awesome-cursor](https://github.com/)
   - [awesome-prompt-engineering](https://github.com/)

2. **发布到社交媒体**
   - Twitter/X：使用 `#AI` `#Agent` `#Skill` `#Claude` `#Cursor` 标签
   - V2EX / 掘金 / 知乎 中文社区
   - 即刻 App 中文 AI 圈

3. **写一篇博客介绍**
   - 项目背景
   - 设计理念
   - 实际使用案例
   - 后续规划

### 中期可做

1. **录制演示视频** - 展示真实使用效果
2. **写英文版 README** - 拓展国际用户
3. **添加多语言支持** - 提供英文版 Skill
4. **建立 Discord/微信群** - 社区运营

---

## 📊 仓库健康度检查清单

发布后逐项确认：

- [ ] README.md 显示正常（带 badges）
- [ ] LICENSE 文件在仓库根目录
- [ ] Topics 已添加
- [ ] Issues / Discussions 已启用
- [ ] 第一个 Release 已创建
- [ ] GitHub Actions 跑通（绿勾）
- [ ] .gitignore 正确排除了 .bak 文件
- [ ] 没有上传真实连麦者隐私信息
- [ ] 联系方式已更新（SECURITY.md 中的邮箱）

---

## 🔄 后续更新流程

```bash
# 1. 修改文件
# 2. 提交
git add .
git commit -m "feat: 新增xxx"

# 3. 推送
git push

# 4. CI 会自动跑验证
# 5. 创建 PR（如果是 fork 工作流）
# 6. 合并后自动发布
```

发布新版本时：

```bash
# 更新版本号
# 编辑 CHANGELOG.md 和 skill-metadata.json

git add .
git commit -m "chore: bump version to 2.1.0"
git tag v2.1.0
git push --tags
```

然后到 GitHub → Releases → "Draft a new release" → 选择 v2.1.0 tag

---

## 🆘 遇到问题？

### 推送失败：远程仓库已存在文件

如果 GitHub 上已有 README/LICENSE 等（你勾选了初始化选项），需要先 pull：

```bash
git pull origin main --rebase
git push -u origin main
```

### 推送失败：认证失败

GitHub 现在不支持密码推送，需要用 PAT (Personal Access Token)：

1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token
3. 勾选 `repo`
4. 复制 token
5. 推送时用 token 代替密码

或者用 SSH（更优雅）：

```bash
# 1. 生成 SSH 密钥
ssh-keygen -t ed25519 -C "your_email@example.com"

# 2. 复制公钥
cat ~/.ssh/id_ed25519.pub

# 3. GitHub → Settings → SSH and GPG keys → New SSH key → 粘贴

# 4. 改用 SSH URL
git remote set-url origin git@github.com:你的用户名/dabing-perspective.git
git push -u origin main
```

### 其他问题

- 💬 [GitHub Community](https://github.community/)
- 📖 [GitHub Docs](https://docs.github.com/)

---

> 引用大冰：「**轮子先滚起来。**」
>
> 别想太多，先把仓库推上去。完美主义是发布的天敌。
