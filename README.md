# 🚀 Projeto: Algoritmo de Dijkstra (Python)

## 🎯 Objetivo
O projeto implementa o **algoritmo de Dijkstra**, que encontra o caminho mais curto entre vértices em um grafo ponderado, demonstrando como calcular distâncias mínimas e reconstruir rotas ideais.

## 📁 Estrutura do Projeto
- `dijkstra.py` — Contém a classe Grafo e funções:
  - `dijkstra(grafo, origem)` — calcula as menores distâncias a partir de um vértice inicial.
  - `caminho_minimo(anterior, destino)` — reconstrói o caminho mais curto de origem até um vértice destino.
- `main.py` — Arquivo principal para criar o grafo, executar o algoritmo e exibir os resultados.
- `README.md` — Documentação do projeto.

## 🧩 Explicação do Algoritmo
- O **algoritmo de Dijkstra** calcula a menor distância de um vértice inicial para todos os outros vértices de um grafo ponderado.
- Ele mantém uma lista de distâncias mínimas conhecidas e atualiza iterativamente com base nos pesos das arestas.
- No projeto, calculamos o caminho mais curto de **A até D**, mostrando:
  - Distância mínima de A a todos os vértices.  
  - Caminho mais rápido de A até D.

## 🧠 Funcionalidades
- Calcula a menor distância de um vértice inicial para todos os outros.  
- Reconstrói o **caminho mais curto** entre dois vértices.  
- Permite trabalhar com grafos ponderados.  
- Ideal para demonstrar conceitos de **caminho mínimo**.  
- Pode ser adaptado para calcular caminhos entre quaisquer vértices do grafo.

## 🖼️ Observações
- O algoritmo considera **todos os pesos das arestas**, garantindo que o caminho escolhido seja o de menor custo.  
- Serve como base para estudos de redes, otimização de rotas e aplicações de logística.  
- Pode ser integrado a grafos genéricos para visualização e testes práticos.

## 🎥 Vídeo de Explicação
[Assista à explicação do projeto](https://youtu.be/V2ImKnvdD4U)
