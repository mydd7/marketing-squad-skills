# Changelog

## v0.2.0, not released yet

Structure redesign, prepared locally and pending maintainer approval to
publish:

1. Manager skill `squad-router`: reads metadata, picks skills by name,
   anticipates next steps with human approval and keeps project state in
   `.squad/` markdown files with ready templates.
2. Single precision core in `core/precisao.md`: the 7 rules that apply to
   every delivery now live in one file instead of repeating in all 13
   marketing skills.
3. Context economy pack: `context-economy`, `context-compression` and
   `token-economy-output` rewritten clean with modeled sources credited,
   plus new `context-budget`, `session-handoff` and `example-on-demand`.
4. New skill anatomy: lean `SKILL.md`, `skill.yaml` metadata and simulated
   tests moved to `examples/`, loaded only on demand.
5. December 2026 compatibility: `AGENTS.md` as single source of truth,
   `CLAUDE.md` importing it, `GEMINI.md`, Copilot and Grok Build pointers,
   and `plugin.json` in the Agent Plugins format for ChatGPT and Codex.
   Installation per tool in `docs/compatibilidade.md`.
6. Validator v2: open standard frontmatter, token budget per skill,
   duplicated rule detection, broken internal links, AGENTS.md size limit
   and plugin.json validity.

## v0.1.0

First public release: 13 marketing skills in Brazilian Portuguese with native
market adaptation, simulated test per skill, validator script and
contribution guide.
