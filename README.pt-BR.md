![Marketing Squad Skills, 13 especialistas de marketing para o seu agente de IA](assets/banner-pt.png)

[![licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-0065FF)](LICENSE)
[![validate passing](https://github.com/varela2926/marketing-squad-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/varela2926/marketing-squad-skills/actions/workflows/validate.yml)
[![release v0.2.0](https://img.shields.io/badge/release-v0.2.0-003399)](https://github.com/varela2926/marketing-squad-skills/releases/tag/v0.2.0)
[![skills 20](https://img.shields.io/badge/skills-20-0065FF)](#as-13-skills)

[English](README.md) · **Português** · [Español](README.es.md)

# Marketing Squad

**Marketing Squad Skills: 13 especialistas de marketing para o seu agente de IA.**

Skills de marketing open source para agentes de IA, escritas em português do
Brasil com adaptação nativa de mercado para Brasil, Estados Unidos, Reino Unido,
América Latina e Espanha. Cada skill é um método de trabalho completo: quando
usar, regras que sempre valem, entradas a pedir, método passo a passo,
entregáveis e a lista do que nunca prometer.

Mantido por Alexandre Varela. Licença MIT.

## Por que existe

Prompt de marketing comum produz texto genérico. Estas skills produzem trabalho
com fronteira: só prova real, nenhum número inventado, nenhuma promessa de
receita, aprovação humana antes de publicar, enviar ou gastar. Foram feitas para
pequenos negócios, criadores e agências que usam um agente de IA como parceiro
de trabalho e precisam agir sobre o resultado com segurança.

## As 13 skills

| Skill | Área | O que faz |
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

Cada pasta de skill contém `SKILL.md` (o método), `skill.yaml` (metadados que
o gerente lê) e `examples/teste-simulado.md` (teste simulado trabalhado, com
negócio fictício, carregado só quando um exemplo é pedido).

## O gerente, o núcleo de precisão e a economia de contexto

A versão 0.2 soma três camadas ao time:

1. **Gerente:** [squad-router](skills/squad-router/SKILL.md) lê só os
   metadados, escolhe as skills da tarefa pelo nome, antecipa próximos passos,
   prepara o trabalho completo para aprovação e mantém o estado do projeto em
   markdown `.squad/`, que sobrevive entre conversas e agentes.
2. **Núcleo de precisão:** [core/precisao.md](core/precisao.md) guarda as 7
   regras de toda entrega em um arquivo só: aprovação humana, sem promessa de
   resultado, número só com fonte, brief vence o padrão sem vencer a
   segurança, sem acesso inventado, dado de terceiro mínimo e fato, hipótese
   e opinião separados.
3. **Economia de contexto:** `context-economy`, `context-compression` e
   `token-economy-output`, mais as novas `context-budget`, `session-handoff`
   e `example-on-demand`. Economia nunca corta verificação, prova, segurança
   nem qualidade, e nunca comprime a copy do cliente.

## Compatibilidade

Fonte única, ponteiros finos por ferramenta. `AGENTS.md` comanda o gerente,
`CLAUDE.md` importa para o Claude Code, `plugin.json` empacota para ChatGPT e
Codex, e o padrão aberto Agent Skills cobre Grok, Antigravity, Copilot e
agentes compatíveis. Instalação passo a passo por ferramenta, com o limite
honesto de chat web sem acesso a arquivos, em
[docs/compatibilidade.md](docs/compatibilidade.md).

## Como usar

1. Instale para a sua ferramenta seguindo
   [docs/compatibilidade.md](docs/compatibilidade.md), ou copie as pastas das
   skills que quiser para o diretório de skills do seu agente.
2. Comece pelo gerente: peça a tarefa em palavras simples, por exemplo:
   "Monte meu posicionamento e um plano de 30 dias. Ainda não tenho cliente
   nem depoimento."
3. O gerente escolhe as skills, segue o método, marca hipótese onde falta
   prova e prepara o trabalho para sua aprovação antes de qualquer envio. O
   estado do projeto vive em markdown `.squad/`, com templates na skill do
   gerente.

Detalhes em [docs/como-usar.md](docs/como-usar.md).

## Conferência de qualidade

Rode o validador antes de abrir um pull request:

```bash
python3 tools/validate_skills.py
```

## Contribuir

Contribuição que melhora o método é bem-vinda: exemplo testado, edição nativa em
espanhol ou inglês, correção com evidência ou conferência nova no validador.
Leia [CONTRIBUTING.md](CONTRIBUTING.md) antes. Toda contribuição passa por
revisão de substância. Pull request trivial ou automatizado é fechado.

## Licença

MIT. Veja [LICENSE](LICENSE).
