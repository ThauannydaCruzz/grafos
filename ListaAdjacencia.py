class Grafo:
    def __init__(self):
        self.lista_adj = {}

    def inserir_vertice(self, vertice):
        if vertice not in self.lista_adj:
            self.lista_adj[vertice] = []
        else:
            print(f"Vértice '{vertice}' já existe.")

    def remover_vertice(self, vertice):
        if vertice in self.lista_adj:
            self.lista_adj.pop(vertice)
            for v in self.lista_adj:
                if vertice in self.lista_adj[v]:
                    self.lista_adj[v].remove(vertice)
        else:
            print(f"Vértice '{vertice}' não encontrado.")

    def inserir_aresta(self, v1, v2):
        if v1 not in self.lista_adj:
            self.inserir_vertice(v1)
        if v2 not in self.lista_adj:
            self.inserir_vertice(v2)
        if v2 not in self.lista_adj[v1]:
            self.lista_adj[v1].append(v2)
        else:
            print(f"Aresta ({v1} -> {v2}) já existe.")

    def remover_aresta(self, v1, v2):
        if v1 in self.lista_adj and v2 in self.lista_adj[v1]:
            self.lista_adj[v1].remove(v2)
        else:
            print(f"Aresta ({v1} -> {v2}) não existe.")

    def calcular_grau(self):
        print("\nGrau de cada vértice:")
        for vertice in self.lista_adj:
            grau_saida = len(self.lista_adj[vertice])
            grau_entrada = sum(1 for v in self.lista_adj if vertice in self.lista_adj[v])
            print(f"{vertice}: Grau de saída = {grau_saida}, Grau de entrada = {grau_entrada}")

    def existe_aresta(self, v1, v2):
        return v1 in self.lista_adj and v2 in self.lista_adj[v1]

    def vizinhos(self, vertice):
        if vertice in self.lista_adj:
            return self.lista_adj[vertice]
        else:
            print(f"Vértice '{vertice}' não encontrado.")
            return []

    def percurso_possivel(self, percurso):
        for i in range(len(percurso) - 1):
            if not self.existe_aresta(percurso[i], percurso[i+1]):
                return False
        return True

    def exibir(self):
        print("\nLista de Adjacência:")
        for vertice, adjacentes in self.lista_adj.items():
            print(f"{vertice} -> {adjacentes}")


if __name__ == "__main__":
    g = Grafo()
    g.inserir_vertice("A")
    g.inserir_vertice("B")
    g.inserir_vertice("C")
    g.inserir_vertice("D")
    g.inserir_aresta("A", "B")
    g.inserir_aresta("A", "C")
    g.inserir_aresta("B", "D")
    g.inserir_aresta("C", "D")
    g.exibir()
    g.calcular_grau()
    print("\nVizinhos de A:", g.vizinhos("A"))
    print("Existe aresta de A para D?", g.existe_aresta("A", "D"))
    print("Existe aresta de A para C?", g.existe_aresta("A", "C"))
    percurso = ["A", "B", "D"]
    print(f"\nPercurso {percurso} é possível?", g.percurso_possivel(percurso))
    g.remover_aresta("A", "C")
    g.remover_vertice("D")
    g.exibir()