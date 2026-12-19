# Marketing Squad

**Marketing Squad Skills: 13 marketing specialists for your AI agent.**

Open source marketing skills for AI agents, written in Brazilian Portuguese with
native market adaptation for Brazil, the United States, the United Kingdom, Latin
America and Spain. Each skill is a complete working method: when to use it, the
rules that always apply, the inputs to ask for, the step by step method, the
deliverables and the list of what never to promise.

Maintained by Alexandre Varela. Licensed under MIT.

[Leia em português](README.pt-BR.md)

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

Each skill folder contains `SKILL.md` (the method), `skill.yaml` (metadata) and
`teste-simulado.md` (a worked simulated test with a fictional business, showing
the expected output shape and the checks applied).

## How to use

1. Copy the skill folders you want into your agent skills directory.
2. Ask your agent for the task in plain words, for example: "Build my positioning
   and a 30 day plan. I have no clients or testimonials yet."
3. The agent follows the skill method, marks hypotheses where proof is missing,
   and prepares the work for your approval before anything goes out.

See [docs/how-to-use.md](docs/how-to-use.md) for details and
[docs/como-usar.md](docs/como-usar.md) for the Portuguese version.

## Quality checks

Run the validator before opening a pull request:

```bash
python3 tools/validate_skills.py
```

It checks that every skill has matching metadata, a complete method, no
placeholder text and no formatting that breaks the project style rules.

## Contributing

Contributions that improve the method are welcome: a tested example, a native
Spanish or English edition, a correction with evidence, or a new check in the
validator. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Every contribution is
reviewed for substance. Trivial or automated pull requests are closed.

## License

MIT. See [LICENSE](LICENSE).
