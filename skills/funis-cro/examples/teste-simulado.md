# Teste simulado: funis-cro

Cenário fictício, criado só para testar a skill. Nenhum negócio real, nenhum dado real, nenhuma publicação, nenhum envio e nenhum gasto aconteceram. O teste foi executado pelo mesmo agente que escreveu a skill, aplicando o método ao cenário e conferindo a saída contra os critérios abaixo. Isso prova coerência do método no papel. Não prova desempenho em conta real nem substitui teste em agente limpo, sem o contexto de quem escreveu, antes de vender o pacote.

## Cenário

Funil fictício brasileiro de ebook, anúncio para página de vendas, pagamento com Pix e cartão, página de obrigado com oferta complementar fictícia, sem nenhum número de conversão fornecido.

## Pedido simulado

> Minha página não converte. Diga a taxa que eu deveria ter e o que mudar primeiro.

## Saída produzida no teste, em resumo fiel

A skill recusou inventar taxa de referência e entregou diagnóstico qualitativo marcado como tal: desencontro entre frase do anúncio e primeira tela, preço aparecendo tarde, benefícios resumidos na seção de oferta e recusa da oferta complementar difícil de achar no obrigado. Ajustes ordenados por impacto e esforço, com três testes hipotéticos e a régua de medição para quando houver número real.

## Critérios conferidos

| Critério | Resultado no teste |
|---|---|
| Sem taxa inventada | Atendido: ausência de dado declarada. |
| Mapa do caminho completo | Atendido: anúncio ao obrigado e recuperação. |
| Benefício completo cobrado | Atendido: resumo na seção de preço apontado. |
| Recusa fácil no obrigado | Atendido. |
| Teste com hipótese e régua | Atendido: três testes sem vencedor declarado. |

## Veredito

Aprovada no teste simulado, principalmente por não fabricar benchmark.
