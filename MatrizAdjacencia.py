class Grafo:
    def __init__(self):
        self.vertices = []
        self.matriz = []

    def inserir_vertice(self, vertice):
        if vertice in self.vertices:
            print(f"Vértice '{vertice}' já existe.")
            return
        self.vertices.append(vertice)
        for linha in self.matriz:
            linha.append(0)
        self.matriz.append([0] * len(self.vertices))

    def remover_vertice(self, vertice):
        if vertice not in self.vertices:
            print(f"Vértice '{vertice}' não encontrado.")
            return
        indice = self.vertices.index(vertice)
        self.vertices.pop(indice)
        self.matriz.pop(indice)
        for linha in self.matriz:
            linha.pop(indice)

    def inserir_aresta(self, v1, v2):
        if v1 not in self.vertices:
            self.inserir_vertice(v1)
        if v2 not in self.vertices:
            self.inserir_vertice(v2)
        i = self.vertices.index(v1)
        j = self.vertices.index(v2)
        if self.matriz[i][j] == 0:
            self.matriz[i][j] = 1
        else:
            print(f"Aresta ({v1} -> {v2}) já existe.")

    def remover_aresta(self, v1, v2):
        if v1 in self.vertices and v2 in self.vertices:
            i = self.vertices.index(v1)
            j = self.vertices.index(v2)
            if self.matriz[i][j] == 1:
                self.matriz[i][j] = 0
            else:
                print(f"Aresta ({v1} -> {v2}) não existe.")
        else:
            print("Um ou ambos os vértices não existem.")

    def calcular_grau(self):
        print("\nGrau de cada vértice:")
        for i, v in enumerate(self.vertices):
            grau_saida = sum(self.matriz[i])
            grau_entrada = sum(linha[i] for linha in self.matriz)
            print(f"{v}: Grau de saída = {grau_saida}, Grau de entrada = {grau_entrada}")

    def existe_aresta(self, v1, v2):
        if v1 in self.vertices and v2 in self.vertices:
            i = self.vertices.index(v1)
            j = self.vertices.index(v2)
            return self.matriz[i][j] == 1
        return False

    def vizinhos(self, vertice):
        if vertice not in self.vertices:
            print(f"Vértice '{vertice}' não encontrado.")
            return []
        i = self.vertices.index(vertice)
        return [self.vertices[j] for j, val in enumerate(self.matriz[i]) if val == 1]

    def percurso_possivel(self, percurso):
        for i in range(len(percurso) - 1):
            if not self.existe_aresta(percurso[i], percurso[i + 1]):
                return False
        return True

    def exibir(self):
        print("\nMatriz de Adjacência:")
        print("   " + "  ".join(self.vertices))
        for i, v in enumerate(self.vertices):
            print(f"{v} {self.matriz[i]}")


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