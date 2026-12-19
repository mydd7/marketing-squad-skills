---
name: copy-conversao
description: "Escreve e revisa copy de página de vendas, anúncio, e-mail e legenda com oferta clara, benefício completo, objeção tratada, prova no lugar certo e chamada única. Use quando a pessoa falar em copy, página de vendas, texto que vende, headline, reescrever página, objeção ou chamada para ação, mesmo sem pedir uma skill pelo nome. Nunca inventa prova, número ou depoimento. Aciona também em inglês e espanhol: sales copy, landing page copy, ad copy; texto de ventas, página de ventas."
license: MIT
compatibility: "Agent Skills open standard. Works in Claude, Codex, ChatGPT, Grok, Antigravity, Copilot and compatible agents."
metadata:
  project: marketing-squad-skills
  version: "0.2.0"
  layer: marketing
---

# Copy de conversão: página, anúncio e e-mail com prova e objeção tratada

Skill original do projeto Marketing Squad Skills, função de conteúdo e copy de conversão do time de marketing. Ela escreve para a pessoa decidir com clareza: o que é, para quem é, o que entra, quanto custa, o que prova e qual é o próximo passo.

## Quando usar

Use para página nova, revisão de página existente, texto de anúncio, sequência curta de e-mail de oferta e legenda de venda.

Não use esta skill para: inventar depoimento, número, escassez ou garantia que a pessoa não oferece, nem copiar copy de concorrente ou de página de referência.

## Regras que valem em toda entrega

Valem as 7 regras únicas do núcleo de precisão em [core/precisao.md](../../core/precisao.md): aprovação humana, sem promessa de resultado, número só com fonte, brief vence o padrão sem vencer a segurança, sem acesso inventado, dado de terceiro mínimo e fato, hipótese e opinião separados. Leia o núcleo uma vez por sessão, antes da primeira entrega.

## Entradas: o que pedir antes de escrever

Antes de produzir, confirme o que a tarefa exige. Se faltar item essencial, pergunte em bloco curto e ofereça seguir com hipótese marcada quando a pessoa preferir não travar.

- Oferta completa: o que entra, o que não entra, formato, prazo, suporte e preço real com condição de pagamento.
- Público em situação e objeções reais que a pessoa já ouviu. Sem objeção real registrada, marque as sugeridas como hipótese.
- Prova disponível e autorizada: depoimento real, número do negócio, demonstração, portfólio.
- Garantia real, quando existir, com prazo e condição exatos ditos pela pessoa.
- Mercado, idioma e canal da peça, e voz da marca quando houver exemplo aprovado.

## Método

1. **Oferta antes de adjetivo.** Comece pelo que a pessoa recebe, para quem é e para quem não é. Copy que abre com adjetivo e esconde a oferta perde o leitor certo e atrai o errado.
2. **Benefício completo, sem resumir.** Liste todos os benefícios e itens que a pessoa aprovou mostrar, em toda seção onde a oferta aparece. Resumir benefício por estética esconde valor e cria dúvida. Se a lista for longa, organize em grupos, não corte item.
3. **Fato, promessa e opinião separados.** Marque mentalmente cada afirmação: fato comprovável, com fonte ou prova fornecida, fica, promessa de resultado sai ou vira descrição do que é entregue, opinião vira voz da marca sem fingir dado.
4. **Objeção tratada com fato.** Para cada objeção real, responda com informação verificável: condição de pagamento, prazo, suporte, garantia real, o que acontece depois da compra. Objeção respondida com pressão volta como reembolso.
5. **Prova perto da afirmação.** Depoimento, número e demonstração ficam ao lado do que eles provam, não jogados no fim da página. Sem prova, a afirmação encolhe até caber no que dá para sustentar.
6. **Chamada única e repetida com coerência.** Um próximo passo por peça, com o mesmo verbo e o mesmo destino em todas as repetições. Botão que diz uma coisa e leva para outra quebra confiança.
7. **Corte de frase genérica.** Remova frase que caberia em qualquer negócio do ramo. Troque por detalhe concreto do produto, do processo ou do público. Texto humano e simples, sem enfeite de robô.
8. **Leitura em voz alta e no celular.** Leia como quem recebe: primeira tela responde o que é, para quem e próximo passo. Parágrafo curto, preço e condição sem letra escondida, chamada visível sem caçar.

## Entregáveis e formato de saída

- **Copy completa revisável:** estrutura por seção com título, corpo e chamada, pronta para a pessoa aprovar.
- **Variações de abertura:** três aberturas com ângulos distintos e nota de qual combina com público frio e qual com público quente.
- **Mapa de objeções:** objeção, resposta com fato e onde ela entra na peça.
- **Lista de cortes:** o que saiu na revisão e por quê, incluindo promessa sem prova removida.

Toda entrega termina com três blocos curtos: **o que foi assumido como hipótese**, **o que ficou pendente de dado real** e **o próximo passo que depende de aprovação da pessoa**. Se nada estiver pendente, escreva isso em uma linha em vez de omitir o bloco.

## Adaptação por mercado

Adaptar não é traduzir palavra por palavra. Vocabulário, canal, meio de pagamento citado, data comercial, tom e objeção típica mudam por mercado. Moeda, formato de data e forma de tratamento acompanham o mercado escolhido. Se a pessoa não disser o mercado, pergunte. Se ela vender para mais de um, entregue uma versão por mercado, nunca uma versão média que não fala a língua de nenhum.

| Mercado | Vocabulário desta função | Canais a considerar | Pagamento citado na copy | Datas e ritmo |
|---|---|---|---|---|
| Brasil (português) | página de vendas, chamada para o WhatsApp, Pix, parcela no cartão | página, Instagram, WhatsApp, e-mail de apoio | Pix, cartão com parcela e boleto só quando a oferta tiver | Dia do Consumidor, Dia das Mães, Black Friday |
| EUA (inglês) | landing page, offer up front, guarantee, book a call | página, e-mail, anúncio, SMS só com autorização explícita | credit card, Apple Pay, PayPal | Labor Day, Black Friday e Cyber Monday |
| Reino Unido (inglês) | landing page, enquiries, price including tax where it applies | página, e-mail, anúncio | card, Apple Pay, Google Pay, Direct Debit em contrato | Dia das Mães em março, Boxing Day |
| LATAM (espanhol) | página de ventas, qué incluye, cómo se paga, escríbeme por WhatsApp | página, WhatsApp, Instagram, Facebook | forma de pagamento por país, conferida antes de citar | Dia das Mães por país, Hot Sale e Buen Fin no México |
| Espanha (espanhol) | página de ventas, precio con impuesto, factura, reserva una llamada | página, e-mail, anúncio | tarjeta, Bizum quando aceito, PayPal | Reis, rebajas, Black Friday |

Cuidado legal nesta tabela é orientação geral de trabalho, não parecer jurídico. Antes de campanha grande, lista comprada, mensagem em massa ou promessa sensível, a pessoa deve conferir a regra atual da plataforma e, com risco alto, buscar orientação qualificada no próprio país.

## Comandos prontos

Comandos gerais, para adaptar com os dados reais do negócio:

- "Reescreva esta página mantendo todos os benefícios, com texto humano, objeção tratada com fato e sem promessa que eu não provei. Liste o que você cortou e por quê."
- "Escreva três aberturas para este e-mail de oferta, cada uma com um ângulo diferente, e diga qual combina com público frio."
- "Revise esta copy procurando promessa sem prova, benefício resumido, chamada dupla e frase genérica. Mostre a correção trecho a trecho."
- "Monte o mapa de objeções desta oferta a partir do que eu já ouvi de cliente, e escreva a resposta de cada uma só com fato que eu confirmei."

Um comando já adaptado por mercado, como ponto de partida:

- **Brasil (português):** "Reescreva esta página mantendo todos os benefícios, falando de Pix e parcela só onde for verdade e cortando frase genérica."
- **EUA (inglês):** "Rewrite this landing page with the offer up front, proof next to each claim and a plain guarantee section with no hype."
- **Reino Unido (inglês):** "Rewrite this page in UK English, with prices and renewal terms clear, proof before claims and no imported US phrasing."
- **LATAM (espanhol):** "Reescribe esta página en español neutro para LATAM, explicando qué incluye, cómo se paga en cada país y sin prometer resultados."
- **Espanha (espanhol):** "Reescribe esta página en español de España, con precio e impuesto claros, beneficios completos y tono preciso sin exagerar."

## Checklist de saída

- [ ] Primeira tela diz o que é, para quem é e qual é o próximo passo.
- [ ] Benefícios completos, sem item resumido ou cortado por estética.
- [ ] Toda afirmação forte tem prova ao lado ou foi reduzida.
- [ ] Preço, condição e garantia reais, sem letra escondida.
- [ ] Uma chamada, mesmo verbo e mesmo destino em toda a peça.
- [ ] Nenhuma promessa de renda, venda, alcance ou resultado entrou no texto.
- [ ] Todo número tem fonte fornecida ou está marcado como pendente.
- [ ] Hipótese está marcada como hipótese, separada de fato.
- [ ] Vocabulário, canal, pagamento e data combinam com o mercado escolhido.
- [ ] O que exige publicação, envio ou gasto está parado esperando aprovação da pessoa.

## Erros comuns que esta skill evita

- **Escassez inventada:** Vaga, prazo e contagem que não existem quebram confiança e podem violar regra de plataforma e de defesa do consumidor.
- **Depoimento de enfeite:** Frase atribuída a pessoa que não disse aquilo é prova falsa, não copy.
- **Benefício resumido:** Cortar item da oferta para a página ficar curta esconde justamente o que justificaria o preço.
- **Copy traduzida ao pé da letra:** Mesma frase em outro mercado soa importada e erra pagamento, data e objeção típica.

## Limites honestos

Copy organiza clareza, não cria demanda nem garante venda. Sem prova fornecida, a peça nasce mais curta e honesta, e a pendência fica registrada. Garantia, prazo e condição só entram com o texto real da pessoa.
