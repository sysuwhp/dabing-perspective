#!/usr/bin/env python3
"""
简单的 Skill 验证脚本 - 检查 SKILL.md 的关键结构。
与 GitHub Actions 中的 validate-skill.yml 类似。
"""
import os
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent
SKILL_FILE = SKILL_DIR / "SKILL.md"


def check_required_files():
    """检查必需文件。"""
    required = [
        "SKILL.md",
        "README.md",
        "LICENSE",
        ".gitignore",
        "CONTRIBUTING.md",
        "CHANGELOG.md",
    ]
    print("\n🔍 Checking required files...")
    missing = []
    for f in required:
        path = SKILL_DIR / f
        if path.exists():
            print(f"  ✅ {f}")
        else:
            print(f"  ❌ {f} (missing)")
            missing.append(f)
    return len(missing) == 0


def check_frontmatter():
    """检查 YAML frontmatter。"""
    print("\n🔍 Validating SKILL.md frontmatter...")
    if not SKILL_FILE.exists():
        print("  ❌ SKILL.md not found")
        return False

    content = SKILL_FILE.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        print("  ❌ SKILL.md must start with YAML frontmatter")
        return False

    # 解析 YAML frontmatter
    match = re.match(r"---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        print("  ❌ Frontmatter not properly closed")
        return False

    fm = match.group(1)
    required_fields = ["name:", "description:"]
    for field in required_fields:
        if field in fm:
            print(f"  ✅ Field present: {field}")
        else:
            print(f"  ❌ Field missing: {field}")
            return False

    return True


def check_safety_patterns():
    """检查敏感内容。"""
    print("\n🔍 Checking safety patterns...")
    issues = []

    for md_file in SKILL_DIR.rglob("*.md"):
        if ".git" in str(md_file) or "node_modules" in str(md_file):
            continue
        content = md_file.read_text(encoding="utf-8")

        # 检查真实手机号（除了示例热线）
        phone_pattern = re.compile(r"\b1[3-9][0-9]{9}\b")
        for match in phone_pattern.finditer(content):
            # 跳过热线（010-xxx, 400-xxx, 1xx 是区号）
            phone = match.group()
            if not (phone.startswith("010") or phone.startswith("400")):
                issues.append(f"{md_file.name}: possible personal phone {phone}")

    if issues:
        for issue in issues:
            print(f"  ⚠️  {issue}")
        return False
    else:
        print("  ✅ No obvious sensitive patterns found")
        return True


def check_dimensions():
    """Darwin 9 维度基础检查。"""
    print("\n🧬 Darwin 9-dimension check...")
    if not SKILL_FILE.exists():
        return False

    content = SKILL_FILE.read_text(encoding="utf-8")
    dimensions = {
        "1. Frontmatter 质量": ["name:", "description:"],
        "2. 工作流清晰度": ["## 回答工作流", "Step"],
        "3. 失败模式编码": ["失败模式", "兜底"],
        "4. 检查点设计": ["CHECKPOINT"],
        "5. 可执行具体性": ["|", "##"],
        "6. 资源整合度": ["references/", "## 调研来源"],
        "7. 整体架构": ["## 心智模型", "## 反模式"],
        "8. 实测表现": ["## 示例对话", "好不好"],
        "9. 反例与黑名单": ["## 反模式", "❌"],
    }

    for dim, keywords in dimensions.items():
        found = sum(1 for kw in keywords if kw in content)
        if found >= len(keywords) * 0.5:
            print(f"  ✅ {dim}: {found}/{len(keywords)}")
        else:
            print(f"  ⚠️  {dim}: {found}/{len(keywords)} (low)")

    return True


def main():
    print("=" * 60)
    print("  dabing-perspective Skill Validation")
    print("=" * 60)

    results = []
    results.append(check_required_files())
    results.append(check_frontmatter())
    results.append(check_safety_patterns())
    results.append(check_dimensions())

    print("\n" + "=" * 60)
    if all(results):
        print("✅ All checks passed!")
        return 0
    else:
        print("⚠️  Some checks failed. See above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
