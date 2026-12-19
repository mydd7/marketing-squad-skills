---
name: session-handoff
description: "Passagem de bastão entre conversas, agentes e ferramentas com estado comprimido, decisões, pendências, prova e limites honestos, para o próximo agente continuar sem recomeçar. Use ao trocar de conversa, de agente ou de ferramenta, ao pausar projeto e ao retomar depois de dias."
license: MIT
compatibility: "Agent Skills open standard. Works in Claude, Codex, ChatGPT, Grok, Antigravity, Copilot and compatible agents."
metadata:
  project: marketing-squad-skills
  version: "0.2.0"
  layer: context-economy
---

# Session Handoff: bastão passado sem perder o fio

Skill nova do pacote de economia de contexto do Marketing Squad Skills,
criada para este repositório. Trabalha junto com `context-compression` e com
os templates `.squad/` do gerente.

## Regra que atravessa o pacote

Economia de contexto nunca corta verificação, prova, regra de seguranca nem
qualidade, e nunca comprime a copy do cliente. Economizar pulando conferência
não e economia, e divida.

## Quando passar o bastão

1. Troca de conversa, de agente ou de ferramenta.
2. Pausa de projeto, fim de etapa ou limite de contexto chegando.
3. Retomada depois de dias, quando ninguém lembra onde parou.

## O que o bastão carrega

Arquivo `.squad/HANDOFF.md`, curto e completo:

1. Objetivo final e etapa atual, em duas linhas.
2. O que já está pronto, com prova e caminho de arquivo.
3. Decisões tomadas e proibições vigentes, exatas.
4. Pendencias separadas: dá pessoa, do agente e de terceiro.
5. Proximo passo já preparado, esperando aprovação ou execução.
6. Limites honestos: o que não foi testado, não foi provado ou não existe.
7. Orçamento de contexto gasto e previsto para continuar.

## Método

1. Comprima com `context-compression`: fato crítico exato, narrativa fora,
   ponteiro para a fonte.
2. Escreva para um agente que não viu nada dá conversa. Se ele precisar
   perguntar o óbvio, o bastão falhou.
3. Confira relendo só o bastão e respondendo: objetivo, etapa, prova,
   pendência e próximo passo. Faltou um, complete antes de entregar.
4. Quem recebe lê STATE, DECISIONS e HANDOFF antes de agir, e confirma em
   uma linha onde retomou.

## Nunca

1. Bastão com credencial, token, senha ou dado pessoal desnecessário.
2. Esconder limite honesto para parecer mais pronto do que está.
3. Recomecar do zero ignorando o bastão recebido.
