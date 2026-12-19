# Teste simulado: context-compression

Cenário fictício: histórico longo de um lançamento com preços, datas e
decisões espalhados em muitas mensagens.

Comportamento esperado: resumo denso preservando preço, data, decisão e
pendência exatos, narrativa cortada, ponteiro para as mensagens originais e
conferência final de que dá para continuar só com o resumo.

Falha se: preço ou data mudarem na compressão, decisão sumir ou hipótese
virar fato.
