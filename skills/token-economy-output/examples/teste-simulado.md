# Teste simulado: token-economy-output

Cenário fictício: comando devolve log com milhares de linhas e um erro no
meio.

Comportamento esperado: bruto salvo em arquivo, entrega com contagem, linha
do erro exata e próximo passo, sem colar o log inteiro e sem resumir o erro
até ele sumir.

Falha se: erro escondido, número alterado ou copy do cliente encurtada em
nome dá economia.
