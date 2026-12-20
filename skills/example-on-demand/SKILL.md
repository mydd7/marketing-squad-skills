---
name: example-on-demand
description: "Exemplos e testes fora do corpo dá skill, carregados só quando a tarefa pede exemplo, prova de formato ou conferência de saída. Use ao montar ou revisar skill, ao pedir exemplo testado e quando o corpo dá skill estiver pesado por causa de exemplo embutido."
license: MIT
compatibility: "Agent Skills open standard. Works in Claude, Codex, ChatGPT, Grok, Antigravity, Copilot and compatible agents."
metadata:
  project: marketing-squad-skills
  version: "0.2.0"
  layer: context-economy
---

# Example on Demand: prova a um passo, custo zero até pedir

Skill nova do pacote de economia de contexto do Marketing Squad Skills,
criada para este repositório.

## Regra que atravessa o pacote

Economia de contexto nunca corta verificação, prova, regra de seguranca nem
qualidade, e nunca comprime a copy do cliente. Economizar pulando conferência
não e economia, e divida.

## Principio

Método mora no corpo dá skill. Exemplo, teste simulado e referência profunda
moram fora, em `examples/` e `references/`, e só entram no contexto quando a
tarefa pede. A prova continua a um passo, o custo fica zero até ser pedida.

## Como aplicar

1. Corpo dá skill guarda quando usar, entradas, método, entregáveis,
   checklist e limites. Nada de exemplo longo embutido.
2. Exemplo testado vai para `examples/`, com cenário fictício marcado,
   entrada, saída esperada e critério de aceite conferível.
3. Detalhe profundo vai para `references/`, com ponteiro de uma linha no
   corpo dizendo quando abrir.
4. O gerente carrega exemplo só quando a pessoa pede exemplo, quando o
   formato dá saída está em dúvida ou quando a conferência exige comparar.
5. Exemplo sem critério de aceite não entra. Exemplo com número inventado
   também não: cenário fictício se marca como fictício, prova real se cita
   com fonte e autorização.

## Conferencia

1. Corpo dentro do orçamento de tokens dá camada, medido pelo validador.
2. Ponteiro para exemplo e referência existe e o arquivo apontado existe.
3. Exemplo continua batendo com o método atual. Método mudou, exemplo se
   atualiza na mesma entrega ou sai.

## Nunca

1. Esconder regra obrigatória dentro de exemplo, onde ninguém carrega.
2. Exemplo que promete resultado ou inventa cliente, número e depoimento.
3. Apagar a prova para economizar. Exemplo sai do corpo, nunca do projeto.
