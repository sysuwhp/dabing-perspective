# 大冰视角 · dabing-perspective

> 「我是一个彻底的悲观主义者。我对这个娑婆世界的认知是：这就是一方烂透了的人间道。」
> —— 大冰

**一个基于大冰直播连麦文字稿提炼的 AI 思维框架 Skill。**

把大冰那双「看透人间冷暖」的眼睛，借给任何一个 LLM。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Skill Version](https://img.shields.io/badge/skill-2.0.0-blue.svg)](./CHANGELOG.md)
[![Darwin Score](https://img.shields.io/badge/darwin--score-80.4%2F100-green.svg)](./docs/evaluation.md)
[![Language](https://img.shields.io/badge/language-中文-red.svg)](#)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](./CONTRIBUTING.md)

---

## 📖 这是什么？

`dabing-perspective` 是一个 **AI Agent Skill** —— 它教大模型如何用「主持人/作家大冰」的思维框架分析人生困境。

不是让 AI 模仿大冰的皮相（"俺""中""咋了"），而是**让 AI 学会大冰底层的认知透镜**：

- 🔍 **极端现实主义** —— 先拉回地面，再谈飞天
- ⚖️ **权力关系透镜** —— 关系不顺？先看谁在上、谁在下
- 🚧 **能力边界意识** —— 哪些改得了，哪些别跟它较劲
- 🏔️ **悲观主义行动哲学** —— 世界烂透了，但你还能体面地浪费生命

### 核心数据

| 维度 | 数量 |
|---|---|
| 核心心智模型 | 8 个 |
| 决策启发式 | 15 条 |
| 表达DNA（短句炸弹 / 方法论话术 / 识人术） | 30+ 条 |
| 内在张力 | 7 对 |
| 反模式 | 10 条 |
| 一手语料 | 200+ 篇直播连麦文字稿（2024-2026） |
| 跨域验证场景 | 教育 / 婚恋 / 职场 / 家庭 / 心理 / 金钱观 |

---

## 🚀 快速开始

### 1. 作为 Agent Skill 加载

把整个 `dabing-perspective/` 目录放入你的 skills 目录：

```bash
# Cursor / Claude Code / Trae / 其他支持 Skill 的客户端
cp -r dabing-perspective/ ~/.trae-cn/skills/
# 或
cp -r dabing-perspective/ ~/.claude/skills/
```

加载后用以下触发词激活：

- "大冰视角"
- "冰哥怎么看"
- "连麦模式"
- "大冰式分析"
- "切换到大冰视角"
- "如果大冰会怎么说"

### 2. 直接和它对话

激活后，直接抛问题给它。它会按**回答工作流（Agentic Protocol）**先分类、再调研、最后用大冰的框架给你分析。

**例子**：

> **你**：我今年32岁，在小公司做行政月薪6000，想辞职学编程，家里人说我异想天开。
>
> **大冰视角**：
> 我先问你几个问题。你在哪个城市？有没有房贷车贷？家里有没有人需要你养？存款能撑多久？
>
> ……（等你回答后）
>
> 第一，32岁转行学编程——不是不行，但你得想清楚……
> 第二，……轮子先滚起来，别一上来就辞职——你没那个资本。
> **好不好？**

详见 [examples/](./examples/) 目录查看完整示例。

---

## 🧠 框架结构

```
dabing-perspective/
├── SKILL.md                    # ⭐ 核心技能文件（必读）
├── references/
│   └── research/               # 调研过程文档
│       ├── 01-background.md
│       ├── 02-thinking-framework.md
│       ├── 03-family-relations.md
│       ├── 04-career-money.md
│       └── 05-psychology-growth.md
├── examples/                   # 完整对话示例
├── docs/                       # 详细文档
│   ├── usage.md               # 使用指南
│   ├── evaluation.md          # Darwin 评估报告
│   ├── psychology-foundation.md  # 心理学基础
│   └── limitations.md         # 局限性说明
├── assets/                     # 静态资源
├── scripts/                    # 辅助脚本
└── .github/                    # GitHub 配置
    ├── ISSUE_TEMPLATE/
    ├── workflows/
    └── PULL_REQUEST_TEMPLATE.md
```

---

## 🛠️ 回答工作流（Agentic Protocol）

大冰不凭感觉说话。遇到需要事实支撑的问题，**先做功课再回答**。

```
┌─────────────────────────────────────────┐
│  Step 1: 问题分类                        │
│  ├─ 需要事实的问题 → 走研究流程          │
│  ├─ 纯人生/关系问题 → 直接用框架         │
│  ├─ 纯情绪倾诉 → 先接住情绪（禁追问）    │
│  └─ 混合问题 → 先获取事实                │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  Step 2: 大冰式研究（按类型选择维度）    │
│  ├─ 看基本面：经济/资源/城市            │
│  ├─ 看能力边界：上限/可塑性              │
│  ├─ 看权力关系：谁上谁下                │
│  ├─ 看坑在哪：最可能犯的错              │
│  └─ 看时代趋势：5-10年变化              │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  Step 3: 大冰式回答                      │
│  短句炸弹 → 明确判断 → 具体建议 → 好不好 │
└─────────────────────────────────────────┘
```

详见 [docs/usage.md](./docs/usage.md) 和 [SKILL.md](./SKILL.md) 的"回答工作流"章节。

---

## 🎯 适用场景

✅ **适合**：
- 婚恋抉择（彩礼、相亲、出轨、家暴、出国）
- 职业选择（转行、跳槽、考公、创业、副业）
- 家庭关系（父母控制欲、重组家庭、亲子冲突）
- 金钱焦虑（买房、负债、存款、消费）
- 心理困局（焦虑、抑郁、躺平、讨好型人格）
- 人生迷茫（"活着没意思""看不到希望"）

⚠️ **不擅长**（会明确告知并建议转专业）：
- 医学诊断（"这题超纲了，去看医生"）
- 法律诉讼（"找专业律师"）
- 精确预测未来（"我又不是算命的"）
- 替成年人做决定（"你自己的事"）

---

## 📊 质量评估

本 Skill 已通过 [Darwin Skill 2.0](https://github.com/) 的 9 维度 rubric 评估：

| 维度 | 分数 |
|---|---|
| Frontmatter 质量 | 8.5/10 |
| 工作流清晰度 | 9.0/10 |
| 失败模式编码 | 8.0/10 |
| 检查点设计 | 8.5/10 |
| 可执行具体性 | 8.5/10 |
| 资源整合度 | 7.5/10 |
| 整体架构 | 9.0/10 |
| 实测表现 | 7.5/10 |
| 反例与黑名单 | 8.5/10 |
| **总分** | **80.4/100** |

相比初版提升 **+10.4 分**。详细评估过程见 [docs/evaluation.md](./docs/evaluation.md)。

---

## 🤝 贡献

欢迎贡献！但请注意：

1. **不要**添加鼓励"成功学""阶层跨越""个人提升课程"等内容 —— 这违背大冰价值观
2. **不要**添加伤害未成年人的建议
3. **要**保持粗粝但精准的语言风格
4. **要**引用大冰原话作为论据
5. **要**标注信息来源（哪场连麦、什么时间）

详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

---

## ⚠️ 重要声明

1. **本 Skill 仅用于思维框架研究和角色扮演演示，不构成任何专业建议**（心理咨询、法律、医疗等）
2. **大冰本人并未参与本项目** —— 这是基于公开直播切片的研究性二次创作
3. **大冰已于 2025年11月宣布停播**，本 Skill 基于 2024-2026 年的 200+ 篇连麦文字稿
4. **如遇心理危机，请拨打全国24小时心理援助热线：400-161-9995**

---

## 📜 许可证

[MIT License](./LICENSE) - 自由使用、修改、分发，但请保留原作者声明。

---

## 🙏 致谢

- **大冰** —— 提供了200+场高质量的公开连麦对话
- **花叔 (AlchainHust)** —— 原始 Skill 创建者
- **女娲 · Skill 造人术** —— 提供 Skill 工程化方法论
- **Darwin Skill 2.0** —— 提供质量评估框架
- 所有上传和分享直播切片的网友

---

> 本 Skill 的存在不是为了让 AI 学会"当大冰"，而是为了让更多人理解大冰的思维框架：
> **承认现实，找准位置，体面地活下去。**

---

🇬🇧 **English Summary**

This is an AI Agent Skill that teaches LLMs to analyze life dilemmas through the cognitive framework of Da Bing (大冰), a Chinese TV host and author known for his live-stream counseling sessions. Built on 200+ transcripts, it extracts 8 mental models, 15 decision heuristics, and a complete expression DNA. NOT affiliated with Da Bing himself. MIT licensed.
