#!/usr/bin/env python3
"""
拆分 test-prompts.md 为独立的 prompt 文件。
用于自动化测试。
"""
import os
import re
import sys
from pathlib import Path

PROMPTS_DIR = Path(__file__).parent.parent / ".test-prompts" / "individual"
SOURCE_FILE = Path(__file__).parent.parent / "examples" / "test-prompts.md"


def split_prompts():
    if not SOURCE_FILE.exists():
        print(f"❌ Source file not found: {SOURCE_FILE}")
        sys.exit(1)

    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)

    content = SOURCE_FILE.read_text(encoding="utf-8")

    # 匹配 ### 测试 N: [场景名]
    pattern = re.compile(
        r"### (测试 \d+): (.+?)\n\n```text\n(.+?)\n```",
        re.DOTALL,
    )

    matches = pattern.findall(content)
    print(f"🔍 Found {len(matches)} test prompts")

    for test_id, scene, prompt in matches:
        # 清理文件名
        safe_scene = re.sub(r"[^\w\-]", "_", scene)
        filename = f"{test_id.replace(' ', '_')}_{safe_scene}.txt"
        filepath = PROMPTS_DIR / filename

        filepath.write_text(prompt.strip() + "\n", encoding="utf-8")
        print(f"✅ {filename}")

    print(f"\n📁 All prompts saved to: {PROMPTS_DIR}")


if __name__ == "__main__":
    split_prompts()
