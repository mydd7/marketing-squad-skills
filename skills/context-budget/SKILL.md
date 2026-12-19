---
name: context-budget
description: "Orçamento de contexto por tarefa: antes de começar, declarar o que vai carregar, custo estimado em tokens, teto dá tarefa e o que fica de fora, e conferir no fim. Use em tarefa grande, projeto retomado, várias skills juntas ou quando a conversa estiver pesada e cara."
license: MIT
compatibility: "Agent Skills open standard. Works in Claude, Codex, ChatGPT, Grok, Antigravity, Copilot and compatible agents."
metadata:
  project: marketing-squad-skills
  version: "0.2.0"
  layer: context-economy
---

# Context Budget: orçamento declarado antes de gastar

Skill nova do pacote de economia de contexto do Marketing Squad Skills,
criada para este repositório.

## Regra que atravessa o pacote

Economia de contexto nunca corta verificação, prova, regra de seguranca nem
qualidade, e nunca comprime a copy do cliente. Economizar pulando conferência
não e economia, e divida.

## Método

1. Antes de começar, liste o que a tarefa realmente precisa carregar: estado
   `.squad/`, núcleo de precisão, skills escolhidas pelo gerente e arquivos
   alvo. O resto fica de fora, declarado.
2. Estime o custo de cada item em tokens, caracteres divididos por quatro
   como aproximação honesta, e some o total previsto.
3. Declare o teto dá tarefa com a pessoa quando o custo for alto ou a
   conversa já estiver pesada. Teto e acordo, não chute escondido.
4. Carregue em camadas: metadado, corpo dá skill relevante, referência e
   exemplo só sob demanda. Se o custo passar do previsto, pare e renegocie
   antes de continuar gastando.
5. No fim, confira o gasto real contra o previsto e registre em
   `.squad/STATE.md` o que custou mais, para a próxima tarefa nascer mais
   barata.

## Tetos de referência do projeto

1. Metadado de skill no índice: perto de 100 tokens por skill.
2. Corpo de skill de marketing: até 4.000 tokens estimados.
3. Corpo de skill de economia ou gerente: até 3.000 tokens estimados.
4. Nucleo de precisão: carregado uma vez por sessão, nunca por tarefa.
5. Exemplo e referência: zero enquanto não forem pedidos.

Teto e referência de projeto conferida pelo validador, não promessa de preço
de nenhuma ferramenta. Preco de token muda por fornecedor e plano, e número
de preço só entra com fonte conferida na tarefa.

## Nunca

1. Declarar orçamento e gastar o dobro em silêncio.
2. Cortar verificação ou prova para caber no teto. Estourou, renegocia.
3. Inventar preço de token ou economia prometida sem medição.
