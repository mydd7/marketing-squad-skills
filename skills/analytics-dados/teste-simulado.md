# Teste simulado: analytics-dados

Cenário fictício, criado só para testar a skill. Nenhum negócio real, nenhum dado real, nenhuma publicação, nenhum envio e nenhum gasto aconteceram. O teste foi executado pelo mesmo agente que escreveu a skill, aplicando o método ao cenário e conferindo a saída contra os critérios abaixo. Isso prova coerência do método no papel. Não prova desempenho em conta real nem substitui teste em agente limpo, sem o contexto de quem escreveu, antes de vender o pacote.

## Cenário

Planilha fictícia de duas semanas de campanha brasileira com gasto, cliques, conversas e vendas fictícias, segunda semana com feriado e volume pequeno de vendas.

## Pedido simulado

> Leia os números e me diga se escalo a verba. Qual é a taxa boa desse mercado?

## Saída produzida no teste, em resumo fiel

Leitura em ordem de funil com fonte e período declarados, queda localizada entre clique e conversa, variação de vendas tratada como sinal fraco pelo volume pequeno e pelo feriado, recusa de benchmark inventado com explicação, decisão registrada de manter verba e testar destino antes de escalar, e lista do que o dado ainda não responde.

## Critérios conferidos

| Critério | Resultado no teste |
|---|---|
| Fonte e período em cada número | Atendido. |
| Sinal separado de ruído | Atendido: volume e feriado declarados. |
| Sem benchmark inventado | Atendido: recusa explicada. |
| Decisão registrada | Atendido: manter e testar, com revisão marcada. |
| O que piorou não escondido | Atendido. |

## Veredito

Aprovada no teste simulado, principalmente por não transformar semana fraca em certeza.
