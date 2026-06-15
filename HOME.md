# 🏠 主页 · Home

> Welcome to dabing-perspective! 欢迎来到大冰视角。

---

## 🚀 三步开始使用

### 1️⃣ 选择你的客户端

| 客户端 | 支持情况 | 说明 |
|---|---|---|
| Cursor | ✅ | 全球最流行的 AI IDE |
| Claude Code | ✅ | Anthropic 官方 CLI |
| Trae CN | ✅ | 字节跳动 AI IDE（国内） |
| Windsurf | ✅ | Codeium 旗下 |
| Cline | ✅ | VSCode 扩展 |

### 2️⃣ 安装 Skill

```bash
# 克隆仓库
git clone https://github.com/sysuwhp/dabing-perspective.git

# 复制到 skills 目录
# Trae:
cp -r dabing-perspective/ ~/.trae-cn/skills/
# Claude Code:
cp -r dabing-perspective/ ~/.claude/skills/
# Cursor:
cp -r dabing-perspective/ ~/.cursor/skills/

# 重启客户端
```

### 3️⃣ 激活 Skill

在客户端中输入：

> "用大冰视角分析一下：_______"

或使用任一[触发词](README.md#触发词)。

---

## 📖 学习路径

### 🆕 如果你是新用户

1. 先读 [README.md](README.md) - 5 分钟了解这是什么
2. 看 [examples/dialogues.md](examples/dialogues.md) - 10 分钟看示例对话
3. 试试激活 Skill，扔一个具体问题给它

### 🔧 如果你是开发者

1. [docs/usage.md](docs/usage.md) - 详细使用指南
2. [SKILL.md](SKILL.md) - 完整框架
3. [docs/evaluation.md](docs/evaluation.md) - 质量评估方法

### 🤝 如果你想贡献

1. [CONTRIBUTING.md](CONTRIBUTING.md) - 贡献指南
2. [examples/test-prompts.md](examples/test-prompts.md) - 测试 prompt 集
3. [scripts/validate-skill.py](scripts/validate-skill.py) - 本地验证

### 🧠 如果你是研究者

1. [docs/psychology-foundation.md](docs/psychology-foundation.md) - 学术基础
2. [references/research/](references/research/) - 调研过程文档
3. [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md) - 致谢

---

## 📚 文档地图

```
dabing-perspective/
├── README.md                          ⭐ 项目主页
├── CHANGELOG.md                       📝 更新日志
├── CONTRIBUTING.md                    🤝 贡献指南
├── CODE_OF_CONDUCT.md                 🛡️ 行为准则
├── SECURITY.md                        🔒 安全策略
├── LICENSE                            ⚖️ MIT 许可证
├── ACKNOWLEDGMENTS.md                 🙏 致谢
├── SKILL.md                           🎯 核心 Skill 文件
├── skill-metadata.json                📋 元数据
│
├── docs/                              📖 详细文档
│   ├── usage.md                       使用指南
│   ├── evaluation.md                  Darwin 评估报告
│   ├── psychology-foundation.md       心理学基础
│   ├── limitations.md                 局限性说明
│   └── FAQ.md                         常见问题
│
├── examples/                          💡 示例
│   ├── dialogues.md                   完整对话示例
│   └── test-prompts.md                测试 prompt 集
│
├── references/                        📚 调研资料
│   └── research/                      调研过程文档
│
├── scripts/                           🛠️ 辅助脚本
│   ├── validate-skill.py              Skill 验证
│   └── split-test-prompts.py          测试 prompt 拆分
│
├── assets/                            🎨 静态资源（预留）
│
└── .github/                           ⚙️ GitHub 配置
    ├── ISSUE_TEMPLATE/                Issue 模板
    ├── workflows/                     GitHub Actions
    └── PULL_REQUEST_TEMPLATE.md       PR 模板
```

---

## 🆘 遇到问题？

- 🐛 [提一个 Issue](https://github.com/sysuwhp/dabing-perspective/issues/new)
- 💬 [在 Discussions 提问](https://github.com/sysuwhp/dabing-perspective/discussions)
- 🔒 [私下报告安全问题](SECURITY.md)
- 📖 [查看常见问题](docs/FAQ.md)

---

> 引用大冰：「**大冰不神话自己，不要拿你们脑海当中的大冰来套我。**」
>
> 我们也不神话这个 Skill。它只是工具 —— 工具好不好用，要看使用的人。
