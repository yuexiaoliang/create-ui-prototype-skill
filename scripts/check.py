"""检查 Agent Skills 文件夹和项目链接，可选生成独立 ZIP。"""

import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile

try:
    import yaml
except ModuleNotFoundError:
    sys.exit("开发检查需要 PyYAML。请在开发环境中运行 python3 -m pip install PyYAML。")


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/create-ui-prototype"


def check_skill(files):
    # 基本字段规则见 https://agentskills.io/specification
    entry = SKILL / "SKILL.md"
    if entry not in files:
        sys.exit(f"缺少 {entry.relative_to(ROOT)}")
    lines = entry.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        sys.exit("SKILL.md 必须以两行 --- 包围的 YAML 元数据开头。")
    end = lines.index("---", 1)
    try:
        fields = yaml.safe_load("\n".join(lines[1:end]))
    except yaml.YAMLError as error:
        sys.exit(f"SKILL.md 的 YAML 格式错误\n{error}")
    if not isinstance(fields, dict) or not any(line.strip() for line in lines[end + 1:]):
        sys.exit("SKILL.md 需要 YAML 字段和非空的 Markdown 正文。")

    allowed = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
    extra = fields.keys() - allowed
    if extra:
        sys.exit(f"含有 Agent Skills 规范以外的字段 {', '.join(map(str, extra))}")
    name = fields.get("name")
    if name != SKILL.name or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        sys.exit(f"SKILL.md 的 name 应与目录名 {SKILL.name} 一致，并符合命名规范。")
    for key in ("license", "allowed-tools"):
        if key in fields and not isinstance(fields[key], str):
            sys.exit(f"{key} 应为字符串。")
    for key, limit in (("description", 1024), ("compatibility", 500)):
        if key == "compatibility" and key not in fields:
            continue
        value = fields.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            sys.exit(f"{key} 必须是 1 到 {limit} 个字符的非空字符串。")
    metadata = fields.get("metadata", {})
    if not isinstance(metadata, dict) or not all(
        isinstance(k, str) and isinstance(v, str) for k, v in metadata.items()
    ):
        sys.exit("metadata 的键和值都应为字符串。")


def skill_files():
    """检查和打包使用同一份文件清单，排除开发环境和缓存。"""
    if SKILL.is_symlink():
        sys.exit("请将真实源码放在 skills/ 下。")
    for path in sorted(SKILL.rglob("*")):
        parts = path.relative_to(SKILL).parts
        if any(p.startswith(".") or p in {"__pycache__", "node_modules"} for p in parts):
            continue
        if path.is_symlink():
            sys.exit(f"请将分发资源放入 Skill 目录，移除符号链接 {path.relative_to(ROOT)}")
        if path.is_file() and path.suffix not in {".pyc", ".pyo"}:
            yield path


def check_links(files):
    docs = [ROOT / "README.md", ROOT / "AGENTS.md"]
    docs.extend(f for f in files if f.suffix == ".md")
    docs.extend((ROOT / "evals").rglob("*.md"))
    errors = []
    for doc in docs:
        for number, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
            for href in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", line):
                link = urlsplit(href)
                if link.scheme == "file" or re.match(r"^[A-Za-z]:[/\\]", href):
                    errors.append(f"{doc.relative_to(ROOT)}:{number}  使用了本机路径 {href}")
                    continue
                if link.scheme or link.netloc or not link.path:
                    continue
                path = Path(unquote(link.path))
                target = (doc.parent / path).resolve()
                # 在 Skill 内，链接指向的文件必须确实随包交付。
                if doc in files:
                    valid = target in files
                else:
                    valid = target.is_relative_to(ROOT) and target.exists()
                if path.is_absolute() or not valid:
                    errors.append(f"{doc.relative_to(ROOT)}:{number}  无效或越界的链接 {href}")
    if errors:
        sys.exit("\n".join(errors))
    print(f"结构检查通过，已检查 {len(docs)} 份 Markdown 的本地文件链接。")


def package(files):
    output = ROOT / "dist" / f"{SKILL.name}.zip"
    output.parent.mkdir(exist_ok=True)
    temp = output.with_suffix(".zip.tmp")
    try:
        with ZipFile(temp, "w", compression=ZIP_DEFLATED) as archive:
            for path in files:
                archive.write(path, path.relative_to(SKILL.parent).as_posix())
        temp.replace(output)
    finally:
        temp.unlink(missing_ok=True)
    print(f"已生成 {output.relative_to(ROOT)}，包含 {len(files)} 个文件。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", action="store_true", help="检查通过后生成 ZIP")
    args = parser.parse_args()
    files = list(skill_files())
    check_skill(files)
    check_links(files)
    if args.package:
        package(files)
