# Bem-vindos à Burger7!

Esta é uma aplicação lúdica, usada para treinamentos sobre o Kafka.
Em resumo ela recebe um pedido via REST, adiciona vários ingredientes e mostra no console o pedido final com todos os
ingredientes adicionados.

Atualmente a aplicação faz o seguinte:

- Recebe um pedido via REST;
- Publica o pedido em um tópico Kafka ('orders');
- O bun-service consome o tópico de pedidos, adiciona o pão e publica no tópico 'added-buns';
- Existem vários ingredientes adicionados, e a ideia é que cada participante adicione um novo ingrediente.
- Existe um tópico chamado 'finished-orders', o último participante deve publicar o pedido finalizado nesse tópico,
  finalizando a execução do pedido.

## O que deve ser feito?

- Cada participante deve adicionar um ingrediente diferente ao pedido atual, seguindo esses passos:
    - Criar um consumidor do Kafka, consumindo do tópico anterior;
        - Registrar o consumidor no api.py;
    - Criar um novo tópico no Kafka para o ingrediente adicionado;
        - Tem exemplos no Makefile
    - Criar um produtor do Kafka, publicando no novo tópico;
    - Adicionar o ingrediente na model Order;
    - Criar um serviço que processa a mensagem consumida, adiciona o ingrediente e publica no novo tópico;

Quando todos os participantes terminarem, o sistema deverá funcionar corretamente, recebendo o pedido, adicionando
todos os ingredientes um após o outro e mostrando o pedido final no console.

## Dicas

- Tem exemplos de criação de tópico no Makefile;
- Tem tanto exemplo de consumidor quanto de produtor já funcionando no projeto;
- O Kafka UI está disponível no http://localhost:8079 e pode ser utilizado para confirmar se as mensagens estão sendo
  publicadas corretamente;
