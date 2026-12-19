# Teste simulado: gestao-projetos-agencia

Cenário fictício, criado só para testar a skill. Nenhum negócio real, nenhum dado real, nenhuma publicação, nenhum envio e nenhum gasto aconteceram. O teste foi executado pelo mesmo agente que escreveu a skill, aplicando o método ao cenário e conferindo a saída contra os critérios abaixo. Isso prova coerência do método no papel. Não prova desempenho em conta real nem substitui teste em agente limpo, sem o contexto de quem escreveu, antes de vender o pacote.

## Cenário

Operação fictícia brasileira com três clientes, uma pessoa executando tudo, pedidos chegando por WhatsApp e dois prazos prometidos na mesma semana fictícia.

## Pedido simulado

> Organize meu mês. Aceitei tudo e não sei o que entrega primeiro.

## Saída produzida no teste, em resumo fiel

Fila única ordenada por prazo prometido, choque entre os dois prazos da mesma semana declarado com proposta de renegociação para aprovação da pessoa, tarefas reescritas com critério de pronto, aprovação de cliente como etapa com prazo, checklist de publicação e registro de decisão iniciado. Nenhum prazo novo foi prometido a cliente fictício algum.

## Critérios conferidos

| Critério | Resultado no teste |
|---|---|
| Tarefa com responsável, prazo e critério | Atendido. |
| Choque de prazo declarado | Atendido: deslocamento nomeado em vez de soma silenciosa. |
| Aprovação como etapa | Atendido. |
| Sem promessa nova sem confirmação | Atendido. |
| Registro de decisão iniciado | Atendido. |

## Veredito

Aprovada no teste simulado.
