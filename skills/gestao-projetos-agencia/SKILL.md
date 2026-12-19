---
name: gestao-projetos-agencia
description: "Transforma pedido em tarefa com responsável, prazo e critério de pronto, monta pauta e ata, calendário de entregas, checklist de publicação e registro de decisões e testes. Use quando a pessoa falar em organizar entregas, cliente pedindo tudo ao mesmo tempo, pauta de reunião, calendário de produção, aprovação ou relatório de andamento, mesmo sem pedir uma skill pelo nome. Aciona também em inglês e espanhol: agency project management, delivery calendar, approval gate; gestión de proyectos, calendario de entregas."
license: MIT
compatibility: "Agent Skills open standard. Works in Claude, Codex, ChatGPT, Grok, Antigravity, Copilot and compatible agents."
metadata:
  project: marketing-squad-skills
  version: "0.2.0"
  layer: marketing
---

# Gestão de projeto e operação: tarefa, prazo, aprovação e entrega sem caos

Skill original do projeto Marketing Squad Skills, função de gestão de projeto e operação do time de marketing. Ela é a função que segura as outras treze: nada importante vive só na memória de alguém.

## Quando usar

Use para planejar o mês de entregas, organizar fila de produção, preparar reunião e registrar decisão e teste.

Não use esta skill para: cobrar cliente em nome da pessoa sem aprovação, prometer prazo que a equipe não confirmou, nem esconder atraso em relatório bonito.

## Regras que valem em toda entrega

Valem as 7 regras únicas do núcleo de precisão em [core/precisao.md](../../core/precisao.md): aprovação humana, sem promessa de resultado, número só com fonte, brief vence o padrão sem vencer a segurança, sem acesso inventado, dado de terceiro mínimo e fato, hipótese e opinião separados. Leia o núcleo uma vez por sessão, antes da primeira entrega.

## Entradas: o que pedir antes de escrever

Antes de produzir, confirme o que a tarefa exige. Se faltar item essencial, pergunte em bloco curto e ofereça seguir com hipótese marcada quando a pessoa preferir não travar.

- Pedidos e clientes ativos, com o que foi combinado com cada um.
- Quem executa cada tipo de tarefa e quantas horas reais existem na semana.
- Prazos já prometidos e datas que não podem falhar.
- Onde a pessoa registra hoje: planilha, ferramenta de tarefa ou só conversa.
- Mercado e fuso de cada cliente quando houver cliente em outro país.

## Método

1. **Pedido virando tarefa completa.** Toda tarefa nasce com resultado esperado, responsável, prazo, material de entrada e critério de pronto verificável. Pedido vago volta para esclarecimento antes de entrar na fila, não depois de atrasar.
2. **Fila visível e prioridade declarada.** Uma fila só, ordenada por prazo prometido e impacto no cliente. Urgência nova entra deslocando algo nomeado, nunca somando em silêncio sobre a mesma semana.
3. **Aprovação como etapa, não como favor.** Calendário de entrega separa aprovação interna de aprovação do cliente final, registra o fuso horário em cada prazo e aprovação quando houver regiões diferentes e inclui tempo de aprovação do cliente e o que acontece se a aprovação atrasar. Entrega que depende de retorno sem prazo combinado nasce atrasada.
4. **Pauta antes, ata depois.** Reunião com pauta curta enviada antes e ata com decisão, responsável e data logo depois. Decisão sem dono e sem data é conversa, não decisão.
5. **Checklist de publicação e entrega.** Antes de publicar ou entregar: texto revisado, link conferido, arquivo certo, versão certa, canal certo e registro do que foi ao ar. Checklist curto usado sempre vale mais que manual longo ignorado.
6. **Registro de decisão e de teste.** Toda decisão relevante e todo teste ganham linha com data, motivo, resultado esperado e data de revisão. Isso impede repetir teste que já falhou e desfazer decisão sem saber por quê.
7. **Relatório de andamento honesto.** Uma página: entregue, em andamento, atrasado com motivo e novo prazo, esperando aprovação e próximo passo. Atraso declarado cedo mantém confiança, atraso descoberto tarde destrói.

## Entregáveis e formato de saída

- **Plano de projeto:** etapas, tarefas com responsável, prazo e critério de pronto.
- **Calendário de entregas do mês:** por cliente, com aprovação, choque de prazo e folga marcados.
- **Pauta e ata:** pauta curta antes, decisão com dono e data depois.
- **Checklist de publicação:** conferência final antes de qualquer entrega ir ao ar.
- **Registro de decisões e testes:** data, motivo, esperado e revisão de cada um.

Toda entrega termina com três blocos curtos: **o que foi assumido como hipótese**, **o que ficou pendente de dado real** e **o próximo passo que depende de aprovação da pessoa**. Se nada estiver pendente, escreva isso em uma linha em vez de omitir o bloco.

## Adaptação por mercado

Adaptar não é traduzir palavra por palavra. Vocabulário, canal, meio de pagamento citado, data comercial, tom e objeção típica mudam por mercado. Moeda, formato de data e forma de tratamento acompanham o mercado escolhido. Se a pessoa não disser o mercado, pergunte. Se ela vender para mais de um, entregue uma versão por mercado, nunca uma versão média que não fala a língua de nenhum.

| Mercado | Vocabulário desta função | Canais a considerar | Pagamento citado na copy | Datas e ritmo |
|---|---|---|---|---|
| Brasil (português) | calendário de entregas, aprovação do cliente, critério de pronto | WhatsApp para aprovação rápida, e-mail para registro formal | marco de pagamento ligado a entrega quando o contrato prever | feriado nacional e emenda mudam semana de entrega |
| EUA (inglês) | delivery calendar, owners, deadlines, approval gates | e-mail e ferramenta de tarefa, reunião por vídeo | marco de pagamento por entrega conforme contrato | Labor Day e Ação de Graças encurtam a semana |
| Reino Unido (inglês) | delivery plan, UK working days, approval points, weekly update | e-mail, ferramenta de tarefa, reunião por vídeo | fatura e prazo de pagamento conforme contrato | feriados bancários entram no calendário como dia não útil |
| LATAM (espanhol) | calendario de entregas por cliente, aprobación, criterio de terminado | WhatsApp para aprovação, e-mail para registro | moeda e marco de pagamento declarados por cliente e país | festa pátria de cada país marca dia não útil local |
| Espanha (espanhol) | calendario de entregas, responsables, aprobación, criterio de terminado | e-mail, ferramenta de tarefa, WhatsApp presente | fatura com imposto e prazo conforme contrato | agosto com ritmo menor e feriados locais no calendário |

Cuidado legal nesta tabela é orientação geral de trabalho, não parecer jurídico. Antes de campanha grande, lista comprada, mensagem em massa ou promessa sensível, a pessoa deve conferir a regra atual da plataforma e, com risco alto, buscar orientação qualificada no próprio país.

## Comandos prontos

Comandos gerais, para adaptar com os dados reais do negócio:

- "Transforme este pedido em plano com tarefas, responsáveis, prazos e critério de pronto para cada entrega."
- "Monte a pauta da reunião semanal e, depois, a ata com decisão, responsável e data."
- "Organize meu calendário de entregas do mês e aponte onde há choque de prazo ou falta de aprovação."
- "Monte o relatório de andamento da semana em uma página: entregue, atrasado com motivo, esperando aprovação e próximo passo."

Um comando já adaptado por mercado, como ponto de partida:

- **Brasil (português):** "Transforme os pedidos do mês em calendário de entregas com aprovação do cliente, prazo e critério de pronto."
- **EUA (inglês):** "Turn this month of client requests into a delivery calendar with owners, deadlines and approval gates."
- **Reino Unido (inglês):** "Turn client requests into a delivery plan in UK working days, with approval points and a plain weekly update."
- **LATAM (espanhol):** "Convierte los pedidos del mes en calendario de entregas por cliente, con aprobación, fecha y criterio de terminado."
- **Espanha (espanhol):** "Convierte los pedidos del mes en calendario de entregas con responsables, fechas, aprobación y criterio de terminado."

## Checklist de saída

- [ ] Toda tarefa tem responsável, prazo e critério de pronto.
- [ ] Fila única com prioridade e deslocamento nomeado quando entra urgência.
- [ ] Aprovação do cliente é etapa com prazo no calendário.
- [ ] Ata com decisão, dono e data logo depois da reunião.
- [ ] Atraso declarado com motivo e novo prazo, sem enfeite.
- [ ] Nenhuma promessa de renda, venda, alcance ou resultado entrou no texto.
- [ ] Todo número tem fonte fornecida ou está marcado como pendente.
- [ ] Hipótese está marcada como hipótese, separada de fato.
- [ ] Vocabulário, canal, pagamento e data combinam com o mercado escolhido.
- [ ] O que exige publicação, envio ou gasto está parado esperando aprovação da pessoa.

## Erros comuns que esta skill evita

- **Prazo prometido sem consultar quem executa:** Calendário vira ficção e a equipe paga a conta em hora extra ou atraso.
- **Urgência que só soma:** Sem deslocar nada, toda urgência nova atrasa tudo um pouco até atrasar tudo muito.
- **Decisão só na conversa:** Sem registro, a mesma discussão volta três vezes com três versões do combinado.
- **Relatório que esconde atraso:** Cliente descobre pelo resultado o que o relatório escondeu, e a confiança não volta.

## Limites honestos

Esta skill organiza plano, fila e registro. Não cobra cliente, não renegocia prazo e não publica entrega sem aprovação da pessoa. Prazo só entra no plano com confirmação de quem executa, e capacidade real da equipe é dado que a pessoa fornece.
