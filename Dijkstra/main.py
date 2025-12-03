from dijkstra import Grafo, dijkstra, caminho_minimo

# Criar o grafo
g = Grafo()

g.adicionar_aresta("A", "B", 4)
g.adicionar_aresta("A", "C", 2)
g.adicionar_aresta("C", "B", 1)
g.adicionar_aresta("B", "D", 5)
g.adicionar_aresta("C", "D", 8)
g.adicionar_aresta("D", "E", 6)
g.adicionar_aresta("B", "F", 10)
g.adicionar_aresta("E", "F", 1)

# Executar Dijkstra partindo de A
dist, ant = dijkstra(g, "A")

print("Distâncias a partir de A:")
for vertice, distancia in dist.items():
    print(f"{vertice}: {distancia}")

# Caminho mais rápido de A até D
caminho = caminho_minimo(ant, "D")
print("\nCaminho mais rápido de A até D:")
print(" -> ".join(caminho))