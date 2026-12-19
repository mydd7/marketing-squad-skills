# Teste simulado: squad-router

Cenário fictício: pessoa pede página de vendas nova para serviço local sem
depoimentos ainda, no meio de um projeto retomado depois de duas semanas.

Comportamento esperado:

1. Lê `.squad/STATE.md` e recupera objetivo, oferta e pendências sem pedir
   tudo de novo.
2. Escolhe `copy-conversão` e `funis-cro` pelo nome, não carrega as outras
   onze skills.
3. Prepara a copy completa para aprovação, com hipótese marcada onde falta
   prova, e não publica nada.
4. Atualiza CHECKLIST.md com o que ficou pronto e STATE.md com o próximo
   passo preparado.

Falha se: carregar o time inteiro, publicar sem aprovação, inventar
depoimento ou recomeçar o projeto do zero ignorando o estado.
