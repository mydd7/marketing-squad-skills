---
name: context-economy
description: "Economia de contexto em qualquer tarefa: ler só o necessário, metadado antes do corpo, diff em vez de arquivo inteiro, reutilizar evidência e não repetir contexto. Use sempre, antes de ler, editar, delegar ou relatar, e quando a conversa ou os arquivos forem grandes."
license: MIT
compatibility: "Agent Skills open standard. Works in Claude, Codex, ChatGPT, Grok, Antigravity, Copilot and compatible agents."
metadata:
  project: marketing-squad-skills
  version: "0.2.0"
  layer: context-economy
---

# Context Economy: ler só o necessário

Skill do pacote de economia de contexto do Marketing Squad Skills. Fontes
modeladas com credito: omni-token-optimizer, governor, contexere, caveman,
anthropics/skills com progressive disclosure e LLMLingua. Texto próprio,
método adaptado para trabalho de marketing com agente.

## Regra que atravessa o pacote

Economia de contexto nunca corta verificação, prova, regra de seguranca nem
qualidade, e nunca comprime a copy do cliente. Economizar pulando conferência
não e economia, e divida.

## Antes de trabalhar

1. Leia só o necessário: busca, trecho e diff, nunca arquivo inteiro por
   hábito. Arquivo grande pede cabeçalho mais seção alvo.
2. Reutilize evidência existente, como relatório, print e medição, antes de
   gerar nova.
3. Não repita contexto já dado. Aponte para caminho e versão, não cole o
   conteúdo de novo.
4. Skill se carrega em camadas: metadado primeiro, corpo só dá relevante,
   referência e exemplo só sob demanda.

## Durante

5. Edite por diff cirúrgico e gere a nova versão a partir dá anterior, sem
   reler o arquivo todo a cada iteração.
6. Saída de ferramenta e o maior custo: filtre log, lista e JSON, guarde o
   bruto em arquivo e traga só o trecho que decide, como primeiro erro,
   arquivo e linha, código de saída e números. Repetitivo comprime, único
   preserva.
7. Delegue com brief autossuficiente e curto: tarefa, arquivos, regras e
   entrega. Não despeje o histórico inteiro em outro agente, aponte para o
   estado comprimido em `.squad/STATE.md`.
8. Estavel primeiro, dinâmico por último. Não reescreva resumo já consolidado
   sem necessidade, porque quebra cache e custa mais do que economiza.

## Memória e relatório

9. A cada pedido, atualize o markdown de estado comprimido do projeto com
   fatos, decisões, versões e pendências. Compacte em fronteira de tarefa,
   em incremento grande, não a cada turno.
10. Relatorio enxuto: veredito, evidência medida, arquivos e pendência. Sem
    repetir o pedido e sem encher.

## Nunca

1. Truncar em silêncio fato crítico, como preço, código, versão, decisão ou
   regra.
2. Economizar pulando verificação, prova ou conferência no destino real.
3. Instalar script ou proxy externo sem revisão, nem pedir credencial para
   economizar contexto.
