---
name: token-economy-output
description: "Saída interna enxuta e filtro de saída de ferramenta: relatório direto, log filtrado e brief curto, sem tocar na copy final do cliente. Use em brief, relatório interno, log e resultado de comando grande."
license: MIT
compatibility: "Agent Skills open standard. Works in Claude, Codex, ChatGPT, Grok, Antigravity, Copilot and compatible agents."
metadata:
  project: marketing-squad-skills
  version: "0.2.0"
  layer: context-economy
---

# Token Economy Output: saída enxuta, copy intacta

Skill do pacote de economia de contexto do Marketing Squad Skills. Fontes
modeladas com credito: caveman, governor, contexere e observation masking.
Texto próprio.

## Regra que atravessa o pacote

Economia de contexto nunca corta verificação, prova, regra de seguranca nem
qualidade, e nunca comprime a copy do cliente. Economizar pulando conferência
não e economia, e divida.

## Saída interna

1. Sem filler, sem repetir o pedido, sem abertura vazia. Fato, número,
   caminho e decisão.
2. Codigo, comando, erro, caminho e número vao byte a byte, nunca
   comprimidos.
3. Para a pessoa, linguagem clara e curta, sem cara de robô. Economia não
   vira texto telegráfico incompreensível.
4. Copy de página, anúncio, e-mail e legenda nunca e comprimida por está
   skill. Copy se escreve para vender com clareza, não para caber em orçamento
   de token.

## Filtro de ferramenta

1. Log, lista ou JSON grande: salve o bruto em arquivo e traga contagem mais
   trecho que decide, como primeiro erro, arquivo e linha, código de saída e
   extremos. Duplicado comprime, único preserva.
2. Arquivo já lido se cita por caminho e versão, não se relê nem se cola de
   novo.
3. Busca estreita primeiro. Amplie só se faltar evidência, e diga que
   ampliou.

## Nunca

1. Esconder erro atrás de resumo bonito.
2. Cortar número, preço ou código para economizar.
3. Aplicar saída enxuta na copy final do cliente.
