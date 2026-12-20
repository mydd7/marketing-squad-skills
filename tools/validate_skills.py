#!/usr/bin/env python3
"""Validate the Marketing Squad Skills repository, v0.2 format.

Checks:
1. Every skill has SKILL.md, skill.yaml and examples/teste-simulado.md.
2. Frontmatter uses only open standard fields, name matches the folder,
   description present and at most 1024 characters, license MIT.
3. Token budget per skill body, estimated as characters divided by 4:
   marketing layer up to 4000, manager and context economy up to 3000.
4. No duplicated precision rules outside core/precisao.md.
5. Internal links in README files, docs and skill bodies resolve.
6. AGENTS.md under 200 lines and 12000 bytes.
7. plugin.json is valid JSON with the required Agent Plugins fields.
8. No placeholder text and no em dash in skill bodies, per project style.
   Pending markers are part of the method and templates, not placeholders.

Exits non-zero and prints every failure found.
"""
import json
import pathlib
import re
import sys
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata"}
BUDGETS = {"marketing": 4000, "manager": 3000, "context-economy": 3000}
PLACEHOLDERS = ["TODO:", "FIXME:", "Lorem ipsum"]
RULE_FINGERPRINTS = [
    "O agente prepara, a pessoa aprova.** Rascunho",
    "Sem promessa de renda, venda, alcance ou resultado.** Esta skill",
    "Dado de terceiro com mínimo necessário.** Lista de contatos",
]


def parse_frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not match:
        return None, text
    fields = {}
    for line in match.group(1).splitlines():
        m = re.match(r"^([a-zA-Z-]+):\s*(.*)$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip().strip('"')
    return fields, text[match.end():]


def check_skill(folder):
    problems = []
    for name in ("SKILL.md", "skill.yaml", "examples/teste-simulado.md"):
        if not (folder / name).is_file():
            problems.append(f"{folder.name}: missing {name}")
    if problems:
        return problems
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    fields, body = parse_frontmatter(text)
    if fields is None:
        return [f"{folder.name}: SKILL.md has no frontmatter"]
    extra = set(fields) - ALLOWED_FIELDS
    if extra:
        problems.append(f"{folder.name}: frontmatter fields outside the open standard: {sorted(extra)}")
    if fields.get("name") != folder.name:
        problems.append(f"{folder.name}: frontmatter name does not match folder")
    desc = fields.get("description", "")
    if not desc:
        problems.append(f"{folder.name}: frontmatter has no description")
    elif len(desc) > 1024:
        problems.append(f"{folder.name}: description has {len(desc)} characters, limit is 1024")
    if fields.get("license") != "MIT":
        problems.append(f"{folder.name}: license must be MIT")
    layer_match = re.search(r"layer:\s*([\w-]+)", text)
    layer = layer_match.group(1) if layer_match else "marketing"
    budget = BUDGETS.get(layer, 4000)
    tokens = len(body) // 4
    if tokens > budget:
        problems.append(f"{folder.name}: body near {tokens} tokens, budget for {layer} is {budget}")
    if body.count("\n## ") < 3:
        problems.append(f"{folder.name}: body has fewer than 3 sections")
    if "\u2014" in body:
        problems.append(f"{folder.name}: contains an em dash, project style forbids it")
    for marker in PLACEHOLDERS:
        if marker in body:
            problems.append(f"{folder.name}: contains placeholder {marker}")
    for fingerprint in RULE_FINGERPRINTS:
        if fingerprint in body:
            problems.append(f"{folder.name}: duplicated precision rule, move it to core/precisao.md")
    yaml_text = (folder / "skill.yaml").read_text(encoding="utf-8")
    if f'name: "{folder.name}"' not in yaml_text:
        problems.append(f"{folder.name}: skill.yaml name does not match folder")
    return problems


def markdown_links(text):
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            if fence is None:
                fence = marker.group(1)
            elif marker.group(1).startswith(fence) and not marker.group(2).strip():
                fence = None
        elif fence is None:
            yield from re.findall(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)', line)


def check_links():
    problems = []
    targets = {p for p in ROOT.rglob("README*.md") if ".git" not in p.parts}
    targets.update((ROOT / "docs").glob("*.md"))
    targets.update(SKILLS.glob("*/SKILL.md"))
    for path in sorted(targets):
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for link in markdown_links(text):
            if re.match(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|//)", link):
                continue
            clean = unquote(re.split(r"[?#]", link, maxsplit=1)[0])
            if not clean:
                continue
            if not (path.parent / clean).resolve().exists():
                problems.append(f"{path.relative_to(ROOT)}: broken internal link {link}")
    return problems


def check_root_files():
    problems = []
    agents = ROOT / "AGENTS.md"
    if not agents.is_file():
        problems.append("AGENTS.md missing")
    else:
        data = agents.read_bytes()
        lines = data.decode("utf-8").count("\n") + 1
        if lines > 200:
            problems.append(f"AGENTS.md has {lines} lines, limit is 200")
        if len(data) > 12000:
            problems.append(f"AGENTS.md has {len(data)} bytes, limit is 12000")
    plugin = ROOT / "plugin.json"
    if not plugin.is_file():
        problems.append("plugin.json missing")
    else:
        try:
            manifest = json.loads(plugin.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            problems.append(f"plugin.json is not valid JSON: {error}")
            manifest = {}
        for field in ("$schema", "name", "version", "description", "license"):
            if field not in manifest:
                problems.append(f"plugin.json missing field {field}")
        if manifest.get("name") != "marketing-squad-skills":
            problems.append("plugin.json name must be marketing-squad-skills")
    if not (ROOT / "core" / "precisao.md").is_file():
        problems.append("core/precisao.md missing")
    return problems


def main():
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not folders:
        print("No skills found.")
        return 1
    problems = []
    for folder in folders:
        problems.extend(check_skill(folder))
    problems.extend(check_links())
    problems.extend(check_root_files())
    if problems:
        print(f"FAILED, {len(problems)} problem(s):")
        for problem in problems:
            print(" -", problem)
        return 1
    print(f"OK, {len(folders)} skills validated, links, AGENTS.md and plugin.json checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
