![Marketing Squad Skills, 13 marketing specialists for your AI agent](assets/banner.png)

[![license MIT](https://img.shields.io/badge/license-MIT-0065FF)](LICENSE)
[![validate passing](https://github.com/varela2926/marketing-squad-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/varela2926/marketing-squad-skills/actions/workflows/validate.yml)
[![release v0.2.0](https://img.shields.io/badge/release-v0.2.0-003399)](https://github.com/varela2926/marketing-squad-skills/releases/tag/v0.2.0)
[![skills 20](https://img.shields.io/badge/skills-20-0065FF)](#the-13-skills)

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

# Marketing Squad

**Marketing Squad Skills: 13 marketing specialists for your AI agent.**

Open source marketing skills for AI agents, written in Brazilian Portuguese with
native market adaptation for Brazil, the United States, the United Kingdom, Latin
America and Spain. Each skill is a complete working method: when to use it, the
inputs to ask for, the step by step method, the deliverables and the list of
what never to promise. Version 0.2 adds a manager that coordinates the team,
a single precision core and a context economy pack, so the agent loads only
what the task needs and never loses the thread of the project.

Maintained by Alexandre Varela. Licensed under MIT.

## Why this exists

Most marketing prompts produce generic text. These skills produce work with a
boundary: real proof only, no invented numbers, no promised revenue, human
approval before anything is published, sent or spent. They were built for small
businesses, creators and agencies that use an AI agent as a working partner and
need the output to be safe to act on.

## The 13 skills

| Skill | Area | What it does |
|---|---|---|
| [estrategia-marketing](skills/estrategia-marketing/SKILL.md) | Marketing strategy | Positioning, audience, offer and a 30 day plan |
| [copy-conversao](skills/copy-conversao/SKILL.md) | Conversion copy | Pages, ads and email with proof and objections handled |
| [funis-cro](skills/funis-cro/SKILL.md) | Funnels and CRO | Path to purchase, friction removed, tests with a hypothesis |
| [midia-paga-meta-google](skills/midia-paga-meta-google/SKILL.md) | Paid media, Meta and Google | Campaigns planned on paper before budget is spent |
| [social-media-calendario](skills/social-media-calendario/SKILL.md) | Social media calendar | Content with intent, hooks and reuse |
| [video-roteiro-curto](skills/video-roteiro-curto/SKILL.md) | Short video scripts | Hook, on screen text and batch recording |
| [email-crm](skills/email-crm/SKILL.md) | Email and CRM | Sequences, segments and frequency without burning the list |
| [seo-conteudo](skills/seo-conteudo/SKILL.md) | Content SEO | Search intent, topic map and pages people actually read |
| [analytics-dados](skills/analytics-dados/SKILL.md) | Analytics and data | Measurement plan, weekly reading and recorded decisions |
| [vendas-prospeccao](skills/vendas-prospeccao/SKILL.md) | Sales and prospecting | Respectful outreach, meetings and proposals without pressure |
| [atendimento-cliente](skills/atendimento-cliente/SKILL.md) | Customer care | Human replies, onboarding and retention |
| [automacao-marketing](skills/automacao-marketing/SKILL.md) | Marketing automation | Trigger, condition, action and human approval |
| [gestao-projetos-agencia](skills/gestao-projetos-agencia/SKILL.md) | Project operations | Tasks, deadlines, approvals and delivery without chaos |

Each skill folder contains `SKILL.md` (the method), `skill.yaml` (metadata the
manager reads) and `examples/teste-simulado.md` (a worked simulated test with
a fictional business, loaded only when an example is asked for).

## The manager, the precision core and context economy

1. **Manager:** [squad-router](skills/squad-router/SKILL.md) reads only skill
   metadata, picks the skills for the task by name, anticipates next steps,
   prepares complete work for approval and keeps project state in `.squad/`
   markdown files that survive across conversations and agents.
2. **Precision core:** [core/precisao.md](core/precisao.md) holds the 7 rules
   that apply to every delivery, in one file: human approval, no promised
   results, numbers only with a source, your brief wins over defaults without
   beating safety, no invented account access, minimum third party data and
   fact, hypothesis and opinion kept apart.
3. **Context economy:** `context-economy`, `context-compression` and
   `token-economy-output`, plus new `context-budget`, `session-handoff` and
   `example-on-demand`. Economy never cuts verification, proof, safety or
   quality, and never compresses client copy.

## Compatibility

One source of truth, thin pointers per tool. `AGENTS.md` runs the manager,
`CLAUDE.md` imports it for Claude Code, `plugin.json` packages the project
for ChatGPT and Codex, and the open Agent Skills format covers Grok,
Antigravity, Copilot and compatible agents. Step by step installation per
tool, with the honest limit of web chat without file access, is in
[docs/compatibilidade.md](docs/compatibilidade.md) (Portuguese).

## How to use

1. Install for your tool following [docs/compatibilidade.md](docs/compatibilidade.md),
   or copy the skill folders you want into your agent skills directory.
2. Start with the manager: ask for the task in plain words, for example:
   "Build my positioning and a 30 day plan. I have no clients or testimonials yet."
3. The manager picks the skills, follows the method, marks hypotheses where
   proof is missing, and prepares the work for your approval before anything
   goes out. Project state lives in `.squad/` markdown, templates included in
   the squad-router skill.

See [docs/how-to-use.md](docs/how-to-use.md) for details and
[docs/como-usar.md](docs/como-usar.md) for the Portuguese version.

## Quality checks

Run the validator before opening a pull request:

```bash
python3 tools/validate_skills.py
```

It checks frontmatter against the open standard, token budget per skill,
duplicated precision rules outside the core, broken internal links, the
AGENTS.md size limit and plugin.json validity.

## Contributing

Contributions that improve the method are welcome: a tested example, a native
Spanish or English edition, a correction with evidence, or a new check in the
validator. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Every contribution is
reviewed for substance. Trivial or automated pull requests are closed.

## License

MIT. See [LICENSE](LICENSE).
