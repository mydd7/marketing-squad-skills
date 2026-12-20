---
name: context-compression
description: "Comprimir memória de conversa, histórico e documento longo sem perder fato crítico, com recente verbatim, resumo denso e ponteiro para a fonte. Use ao atualizar o estado .squad, resumir relatório, preparar passagem de bastão ou quando o contexto crescer demais."
license: MIT
compatibility: "Agent Skills open standard. Works in Claude, Codex, ChatGPT, Grok, Antigravity, Copilot and compatible agents."
metadata:
  project: marketing-squad-skills
  version: "0.2.0"
  layer: context-economy
---

# Context Compression: comprimir sem perder fato

Skill do pacote de economia de contexto do Marketing Squad Skills. Fontes
modeladas com credito: LLMLingua, compactacao hierarquica e memória
estruturada com resumo rolante e recente verbatim. Texto próprio.

## Regra que atravessa o pacote

Economia de contexto nunca corta verificação, prova, regra de seguranca nem
qualidade, e nunca comprime a copy do cliente. Economizar pulando conferência
não e economia, e divida.

## Método

1. Separe instrução e regra, contexto e fato, pergunta e pendência. Regra e
   fato crítico nunca comprimem. Narrativa e repetição, sim.
2. Hierarquia: recente verbatim, médio em resumo denso, antigo em uma linha
   por tema com caminho do arquivo fonte para recuperar o detalhe.
3. Preserve exato: nomes, preços, códigos, versões, URLs, decisões,
   proibições, pendências e quem faz o que. Numero sem fonte não entra.
4. Deduplique: fato repetido em três lugares vira um, com ponteiro.
5. Compacte perto de 60 a 70 por cento do orçamento ou em fronteira de
   tarefa, em incremento grande. Resumo consolidado fica estável, não se
   reescreve toda hora.
6. O original nunca se perde: o resumo aponta para o arquivo completo.
7. Confira relendo o comprimido e testando se dá para continuar o trabalho
   só com ele. Faltou fato crítico, restaure do original.

## Formato dá memória comprimida

Estado atual, decisões e regras, versões e arquivos, pendências dá pessoa,
pendências do agente e limites honestos. Frases curtas, sem enfeite, sem
filler. E o formato de `.squad/STATE.md` e `.squad/MEMORY.md`.

## Nunca

1. Comprimir copy do cliente, preço, código ou decisão.
2. Trocar fato por interpretação sem marcar que e interpretação.
3. Apagar a fonte depois de resumir.
