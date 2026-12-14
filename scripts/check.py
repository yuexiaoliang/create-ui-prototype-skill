"""检查项目中的 Skill 和 Markdown 本地文件链接。"""

import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ModuleNotFoundError:
    sys.exit("当前 Python 环境缺少 PyYAML，请安装后重试。")


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".agents/skills/create-ui-prototype"
CODEX_HOME = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
VALIDATOR = CODEX_HOME / "skills/.system/skill-creator/scripts/quick_validate.py"


def check_skill():
    if not VALIDATOR.is_file():
        sys.exit(f"找不到 {VALIDATOR}，请检查 CODEX_HOME 和本机 skill-creator。")
    result = subprocess.run([sys.executable, VALIDATOR, SKILL])
    if result.returncode:
        sys.exit(result.returncode)

    lines = (SKILL / "SKILL.md").read_text(encoding="utf-8").splitlines()
    end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), None)
    if end is None:
        sys.exit("SKILL.md 的 YAML 头部缺少结束标记。")
    metadata = yaml.safe_load("\n".join(lines[1:end]))
    if metadata["name"] != SKILL.name:
        sys.exit(f"SKILL.md 的 name 应与目录名 {SKILL.name} 一致。")
    if not metadata["description"].strip():
        sys.exit("SKILL.md 缺少有效的 description。")


def check_links():
    docs = [ROOT / "README.md", ROOT / "AGENTS.md"]
    docs.extend(SKILL.rglob("*.md"))
    docs.extend((ROOT / "evals").rglob("*.md"))
    errors = []
    for doc in docs:
        # Skill 需要能随目录单独移走，不能依赖仓库中的测试材料。
        boundary = SKILL if doc.is_relative_to(SKILL) else ROOT
        for number, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
            for href in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", line):
                link = urlsplit(href)
                if link.scheme or link.netloc or not link.path:
                    continue
                path = Path(unquote(link.path))
                target = (doc.parent / path).resolve()
                if path.is_absolute() or not target.is_relative_to(boundary) or not target.exists():
                    errors.append(f"{doc.relative_to(ROOT)}:{number}  无效或越界的链接 {href}")
    if errors:
        sys.exit("\n".join(errors))
    print(f"结构检查通过，已检查 {len(docs)} 份 Markdown 的本地文件链接。")


if __name__ == "__main__":
    check_skill()
    check_links()
