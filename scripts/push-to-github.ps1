#!/usr/bin/env pwsh
# 一键推送到 GitHub
# 仓库: https://github.com/sysuwhp/dabing-perspective

$ErrorActionPreference = "Stop"
$REPO_URL = "https://github.com/sysuwhp/dabing-perspective.git"

Set-Location 'f:\大冰\文字稿\dabing-perspective'

Write-Host "🚀 开始推送 dabing-perspective 到 GitHub..." -ForegroundColor Cyan
Write-Host "📍 仓库地址: $REPO_URL" -ForegroundColor Yellow
Write-Host ""

# Step 1: 检查 Git 是否安装
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "❌ 错误: 未检测到 Git，请先安装 https://git-scm.com/downloads" -ForegroundColor Red
    exit 1
}

# Step 2: 配置 Git 用户（如果未配置）
$userName = git config --global user.name
$userEmail = git config --global user.email
if (-not $userName) {
    Write-Host "⚙️  请输入 Git 用户名:" -ForegroundColor Yellow
    $userName = Read-Host
    git config --global user.name $userName
}
if (-not $userEmail) {
    Write-Host "⚙️  请输入 Git 邮箱:" -ForegroundColor Yellow
    $userEmail = Read-Host
    git config --global user.email $userEmail
}
Write-Host "✅ Git 用户: $userName <$userEmail>" -ForegroundColor Green

# Step 3: 初始化仓库（如果是首次）
if (-not (Test-Path .git)) {
    Write-Host "`n📦 初始化 Git 仓库..." -ForegroundColor Cyan
    git init
    Write-Host "✅ 完成" -ForegroundColor Green
} else {
    Write-Host "✅ Git 仓库已存在" -ForegroundColor Green
}

# Step 4: 添加所有文件
Write-Host "`n📝 添加文件..." -ForegroundColor Cyan
git add .

# 显示状态
$status = git status --short
Write-Host "`n📋 变更预览（前 20 条）:"
$status | Select-Object -First 20 | ForEach-Object { Write-Host "  $_" }
if ($status.Count -gt 20) {
    Write-Host "  ... 共 $($status.Count) 项变更"
}

# Step 5: 提交
Write-Host "`n💾 提交..." -ForegroundColor Cyan
git commit -m "feat: initial release v2.0.0

基于 200+ 篇大冰直播连麦文字稿提炼的 AI Agent Skill

核心内容:
- 8 个核心心智模型
- 15 条决策启发式
- 完整表达DNA（短句炸弹/方法论/识人术）
- 失败模式处理表 + 危机干预护栏
- Darwin 9 维度评估: 80.4/100

文件结构:
- SKILL.md（核心）
- docs/（5 篇详细文档）
- examples/（7 个完整对话 + 10 个测试 prompt）
- references/research/（5 篇调研文档）
- scripts/（验证脚本）
- .github/（CI + Issue/PR 模板）

引用大冰：「好好长大。」"

if ($LASTEXITCODE -ne 0) {
    Write-Host "⚠️  提交可能没产生新内容（已提交过？）" -ForegroundColor Yellow
}

# Step 6: 设置主分支
git branch -M main

# Step 7: 检查远程仓库
$remoteUrl = git remote get-url origin 2>$null
if (-not $remoteUrl) {
    Write-Host "`n🔗 添加远程仓库..." -ForegroundColor Cyan
    git remote add origin $REPO_URL
    Write-Host "✅ 已添加 origin -> $REPO_URL" -ForegroundColor Green
} else {
    Write-Host "✅ 远程仓库已存在: $remoteUrl" -ForegroundColor Green
}

# Step 8: 推送
Write-Host "`n🚀 推送到 GitHub..." -ForegroundColor Cyan
Write-Host "   (如果弹出认证窗口，请输入 GitHub 用户名 + Personal Access Token)" -ForegroundColor Yellow
Write-Host ""

git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n🎉 推送成功!" -ForegroundColor Green
    Write-Host "🌐 访问你的仓库: $REPO_URL" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "📋 接下来建议:" -ForegroundColor Yellow
    Write-Host "  1. 访问仓库设置 -> General -> 添加 Topics: ai, agent, skill, claude, cursor, chinese"
    Write-Host "  2. 启用 Issues 和 Discussions"
    Write-Host "  3. 创建一个 v2.0.0 Release（仓库右侧 Releases -> Create）"
    Write-Host "  4. 查看 Actions 标签页确认 CI 跑通"
} else {
    Write-Host "`n❌ 推送失败" -ForegroundColor Red
    Write-Host ""
    Write-Host "💡 常见问题:" -ForegroundColor Yellow
    Write-Host "  1. 认证失败: 需要 Personal Access Token (Settings -> Developer settings)"
    Write-Host "  2. 远程仓库非空: 先 git pull origin main --rebase 再 push"
    Write-Host "  3. 详细教程: 见 GITHUB_SETUP.md"
}
