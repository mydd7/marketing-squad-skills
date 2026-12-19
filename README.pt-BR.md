# Marketing Squad

**Marketing Squad Skills: 13 especialistas de marketing para o seu agente de IA.**

Skills de marketing open source para agentes de IA, escritas em português do
Brasil com adaptação nativa de mercado para Brasil, Estados Unidos, Reino Unido,
América Latina e Espanha. Cada skill é um método de trabalho completo: quando
usar, regras que sempre valem, entradas a pedir, método passo a passo,
entregáveis e a lista do que nunca prometer.

Mantido por Alexandre Varela. Licença MIT.

[Read in English](README.md)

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

Cada pasta de skill contém `SKILL.md` (o método), `skill.yaml` (metadados) e
`teste-simulado.md` (teste simulado trabalhado, com negócio fictício, mostrando
o formato esperado da saída e as conferências aplicadas).

## Como usar

1. Copie as pastas das skills que quiser para o diretório de skills do seu agente.
2. Peça a tarefa em palavras simples, por exemplo: "Monte meu posicionamento e um
   plano de 30 dias. Ainda não tenho cliente nem depoimento."
3. O agente segue o método da skill, marca hipótese onde falta prova e prepara o
   trabalho para sua aprovação antes de qualquer envio.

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
