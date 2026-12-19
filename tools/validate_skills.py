#!/usr/bin/env python3
"""Validate every skill folder in this repository.

Checks, per skill:
1. SKILL.md, skill.yaml and teste-simulado.md exist.
2. Frontmatter name matches the folder name and a description is present.
3. The method is substantial (at least 800 words) and has section headings.
4. No placeholder text and no em dash, per project style rules.
5. skill.yaml name matches the folder name.

Also checks that relative links in README files point to files that exist.

Exits non-zero and prints every failure found.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
# Note: [PENDENTE: ...] markers are part of the method itself, the way skills
# flag missing real data, so they are not placeholders here.
PLACEHOLDERS = ["TODO:", "FIXME:", "Lorem ipsum"]
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
EXTERNAL_LINK_PREFIXES = ("http://", "https://", "mailto:", "tel:", "#")
FENCED_CODE = re.compile(r"^```.*?^```", re.S | re.M)


def check_skill(folder: pathlib.Path) -> list:
    problems = []
    for name in ("SKILL.md", "skill.yaml", "teste-simulado.md"):
        if not (folder / name).is_file():
            problems.append(f"{folder.name}: missing {name}")
    if problems:
        return problems
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not match:
        problems.append(f"{folder.name}: SKILL.md has no frontmatter")
    else:
        front = match.group(1)
        name_match = re.search(r"^name:\s*\"?([\w-]+)\"?", front, re.M)
        if not name_match or name_match.group(1) != folder.name:
            problems.append(f"{folder.name}: frontmatter name does not match folder")
        if "description:" not in front:
            problems.append(f"{folder.name}: frontmatter has no description")
    words = len(text.split())
    if words < 800:
        problems.append(f"{folder.name}: method too short, {words} words")
    if text.count("\n## ") < 3:
        problems.append(f"{folder.name}: method has fewer than 3 sections")
    if "\u2014" in text:
        problems.append(f"{folder.name}: contains an em dash, project style forbids it")
    for marker in PLACEHOLDERS:
        if marker in text:
            problems.append(f"{folder.name}: contains placeholder {marker}")
    yaml_text = (folder / "skill.yaml").read_text(encoding="utf-8")
    if f'name: "{folder.name}"' not in yaml_text:
        problems.append(f"{folder.name}: skill.yaml name does not match folder")
    return problems


def check_readme_links(readme: pathlib.Path) -> list:
    problems = []
    text = FENCED_CODE.sub("", readme.read_text(encoding="utf-8"))
    label = readme.relative_to(ROOT)
    for target in MARKDOWN_LINK.findall(text):
        if target.startswith(EXTERNAL_LINK_PREFIXES):
            continue
        path = target.split("#", 1)[0].split("?", 1)[0]
        if path and not (readme.parent / path).exists():
            problems.append(f"{label}: broken link {target}")
    return problems


def main() -> int:
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not folders:
        print("No skills found.")
        return 1
    problems = []
    for folder in folders:
        problems.extend(check_skill(folder))
    for readme in sorted(ROOT.rglob("README*.md")):
        if ".git" not in readme.parts:
            problems.extend(check_readme_links(readme))
    if problems:
        print(f"FAILED, {len(problems)} problem(s):")
        for problem in problems:
            print(" -", problem)
        return 1
    print(f"OK, {len(folders)} skills validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
