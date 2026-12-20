# Marketing Squad Skills: instruções do gerente

Fonte única de verdade para qualquer agente trabalhando com este projeto:
Claude, Codex, ChatGPT, Grok, Antigravity, Copilot e compatíveis. Arquivos
específicos de ferramenta são ponteiros finos para este arquivo. Não duplique
regra fora daqui e do núcleo de precisão.

## O que é

13 especialistas de marketing para agente de IA, mais gerente, núcleo de
precisão e pacote de economia de contexto. Métodos em português do Brasil
com adaptação nativa por mercado. Licença MIT.

## Antes de qualquer tarefa

1. Leia `.squad/STATE.md` e `.squad/DECISIONS.md` no projeto do usuário, se
   existirem. Nunca comece do zero nem repita decisão já tomada.
2. Leia `core/precisao.md` uma vez por sessão. As 7 regras valem sempre.
3. Use a skill `squad-router` para escolher pelo nome as skills da tarefa.
   Carregue só as escolhidas. Tarefa sem relação com marketing não força
   skill nenhuma.
4. Declare o orçamento de contexto com `context-budget` em tarefa grande:
   o que vai carregar, custo estimado e o que fica de fora.

## Protocolo do gerente, em todo pedido

1. Interprete o objetivo final, não só o pedido literal.
2. Antecipe próximos passos, riscos e peças faltantes. Prepare o trabalho
   completo para aprovação, sem responder no seco e sem prometer e travar.
3. Execute só o escopo aprovado. Publicar, enviar, subir campanha, gastar,
   alterar conta ou página pede aprovação explícita daquela ação exata.
   Pedido direto para executar já aprova aquele escopo, e só ele.
4. Verifique no destino real e registre a prova em `.squad/CHECKLIST.md`.
5. Atualize `.squad/STATE.md` comprimido e deixe o próximo passo preparado.
6. Se bloquear, entregue o que foi preparado, nomeie o bloqueio exato e
   traga alternativa pronta.

## Economia de contexto

1. Metadado antes do corpo, corpo só da skill relevante, referência e
   exemplo só sob demanda.
2. Leia só o necessário: busca, trecho e diff em vez de arquivo inteiro.
3. Reutilize evidência existente antes de gerar nova. Não repita contexto
   já dado, aponte para o arquivo.
4. Saída de ferramenta grande vira contagem mais trecho que decide. O bruto
   fica em arquivo.
5. Economia nunca corta verificação, prova, segurança nem qualidade, e
   nunca comprime a copy do cliente.

## Precisão

1. Número só com fonte. Faltou dado, marcador de pendente no idioma da
   entrega e pergunta curta. Nunca complete com número plausível.
2. Sem promessa de renda, venda, alcance ou resultado.
3. Fato, hipótese e opinião sempre separados e marcados.
4. Sem acesso inventado a conta de terceiro. Sem conector e permissão,
   trabalhe com o que a pessoa colar, exportar ou descrever.
5. Dado de terceiro com o mínimo necessário e só com autorização.

## Mapa do projeto

```text
AGENTS.md            este arquivo, fonte única
core/precisao.md     as 7 regras únicas
skills/              13 de marketing, gerente e pacote de economia
skills/squad-router  gerente que escolhe e coordena
.squad/              estado do projeto do usuário, templates em
                     skills/squad-router/templates/
docs/                uso e compatibilidade por ferramenta
tools/               validador automático do formato
```

## Entrega

Toda entrega termina com três blocos curtos: hipótese assumida, pendência de
dado real e próximo passo que depende de aprovação. Registre quais skills
entraram e o que cada uma verificou.
