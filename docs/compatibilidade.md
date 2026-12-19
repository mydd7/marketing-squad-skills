# Compatibilidade e instalação por ferramenta

Formato conferido em dezembro de 2026. Fonte única, ponteiros finos por
ferramenta, sem duplicar conteúdo.

## Como o pacote se organiza

```text
AGENTS.md                         fonte da verdade do gerente
CLAUDE.md                         importa @AGENTS.md para o Claude Code
GEMINI.md                         ponteiro para Antigravity e Gemini
.github/muse-instructions.md   ponteiro para GitHub Copilot
.cursor/rules/marketing-squad.mdc ponteiro para Grok Build desktop
plugin.json                       Agent Plugins, ChatGPT e Codex
core/precisao.md                  as 7 regras únicas
skills/<nome>/SKILL.md            padrão aberto Agent Skills
```

Regras de formato que evitam erro:

1. Frontmatter só com campos do padrão aberto: name, description, license,
   compatibility e metadata. Nome igual ao nome da pasta, description até
   1.024 caracteres dizendo o que faz e quando usar.
2. AGENTS.md curto, abaixo de 200 linhas e de 12.000 bytes, para nenhum
   limite de ferramenta cortar o arquivo.
3. Específico de ferramenta só no arquivo da ferramenta, nunca no corpo da
   skill.
4. O validador em `tools/validate_skills.py` confere o formato em todo pull
   request.

## Matriz por ferramenta

| Ferramenta | Regras sempre ativas | Skills | Instalação |
|---|---|---|---|
| Claude e Claude Code | CLAUDE.md importando AGENTS.md | `.claude/skills/` | copiar ou ligar `skills/` |
| Codex | AGENTS.md nativo | `.agents/skills/` ou plugin | plugin.json ou copiar `skills/` |
| ChatGPT | plugin Agent Plugins | `skills/` dentro do pacote | enviar o pacote do plugin |
| Grok e Grok Build | AGENTS.md nativo | `.agents/skills/` e `.grok/skills/` | copiar ou ligar `skills/` |
| Antigravity e Gemini | AGENTS.md e GEMINI.md | `.agents/skills/` | copiar ou ligar `skills/` |
| GitHub Copilot | .github/muse-instructions.md | `.agents/skills/` ou `.claude/skills/` | copiar ou ligar `skills/` |
| Cursor, Zed, Warp, Aider e demais | AGENTS.md | `.agents/skills/` na maioria | copiar ou ligar `skills/` |

## Instalação passo a passo

### Claude Code

1. Clone ou baixe este repositório.
2. Copie a pasta `skills/` para `.claude/skills/` do seu projeto, ou crie um
   link simbólico: `ln -s /caminho/marketing-squad-skills/skills .claude/skills`
3. Copie `AGENTS.md`, `CLAUDE.md` e `core/` para a raiz do projeto.
4. Abra o Claude Code no projeto e peça a tarefa em palavras simples. O
   gerente `squad-router` escolhe as skills pelo nome.

### Codex

1. Clone ou baixe este repositório.
2. Opção plugin: registre a pasta como plugin local, o `plugin.json` na raiz
   já declara o pacote e a skill de abertura `squad-router`.
3. Opção projeto: copie `skills/` para `.agents/skills/` e `AGENTS.md` mais
   `core/` para a raiz.
4. Abra o Codex no projeto e peça a tarefa, ou chame a skill pelo nome.

### ChatGPT

1. Baixe o pacote do plugin a partir deste repositório, com `plugin.json`,
   `skills/` e `core/` na raiz do pacote.
2. Envie o pacote na área de plugins da sua conta, seguindo a tela oficial
   da ferramenta.
3. Ative o plugin e comece pela skill `squad-router`, que é a skill de
   abertura declarada no manifesto.

### Grok e Grok Build

1. Clone ou baixe este repositório.
2. Copie `skills/` para `.agents/skills/` do projeto. No terminal do Grok
   Build, `.grok/skills/` também é lido.
3. Copie `AGENTS.md` e `core/` para a raiz. O ponteiro em `.cursor/rules/`
   cobre o aplicativo desktop.
4. Abra o projeto e peça a tarefa. Confira em Customize, Skills, se as
   skills apareceram.

### Antigravity e Gemini

1. Clone ou baixe este repositório.
2. Copie `skills/` para `.agents/skills/` do projeto.
3. Copie `AGENTS.md`, `GEMINI.md` e `core/` para a raiz. Os dois arquivos de
   regra ficam sempre ativos.
4. Abra o projeto e peça a tarefa. A ferramenta pode pedir aprovação para
   ativar cada skill, aprove só as que o gerente escolher.

### GitHub Copilot e demais agentes

1. Clone ou baixe este repositório.
2. Copie `skills/` para `.agents/skills/` do projeto, pasta lida pela
   maioria dos agentes atuais.
3. Copie `AGENTS.md`, `.github/muse-instructions.md` e `core/` para a
   raiz.
4. Abra o projeto na ferramenta e peça a tarefa em palavras simples.

## Limite honesto

Chat na web sem acesso a arquivos, como ChatGPT ou Grok sem plugin instalado,
não lê pasta do seu computador por mágica. Nesse caso o caminho é instalar o
plugin quando a ferramenta oferece, ou colar o conteúdo do `AGENTS.md` e da
skill escolhida na conversa. Compatível significa caminho documentado e
formato validado por ferramenta, não promessa de que toda tela de toda IA
carrega tudo sozinha.

Este pacote foi validado no formato, pelo validador do repositório. Teste em
cada ferramenta real, conta limpa e versão atual, é etapa separada e entra
no checklist antes de anunciar compatibilidade como provada.
