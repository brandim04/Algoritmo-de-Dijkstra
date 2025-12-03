import heapq

class Grafo:
    def __init__(self):
        self.adj = {}

    def adicionar_aresta(self, u, v, peso):
        if u not in self.adj:
            self.adj[u] = []
        if v not in self.adj:
            self.adj[v] = []
        self.adj[u].append((v, peso))

def dijkstra(grafo, origem):
    dist = {v: float("inf") for v in grafo.adj}
    dist[origem] = 0

    anterior = {v: None for v in grafo.adj}

    heap = [(0, origem)]

    while heap:
        distancia_atual, u = heapq.heappop(heap)

        if distancia_atual > dist[u]:
            continue

        for v, peso in grafo.adj[u]:
            nova_dist = distancia_atual + peso
            if nova_dist < dist[v]:
                dist[v] = nova_dist
                anterior[v] = u
                heapq.heappush(heap, (nova_dist, v))

    return dist, anterior

def caminho_minimo(anterior, destino):
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = anterior[atual]
    caminho.reverse()
    return caminho