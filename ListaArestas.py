class Grafo:
    def __init__(self, direcionado=False):
        self.vertices = set()
        self.arestas = []
        self.direcionado = direcionado

    def inserir_vertice(self, v):
        self.vertices.add(v)

    def remover_vertice(self, v):
        self.vertices.discard(v)
        self.arestas = [a for a in self.arestas if v not in a]

    def inserir_aresta(self, v1, v2):
        if v1 in self.vertices and v2 in self.vertices:
            if self.direcionado:
                if (v1, v2) not in self.arestas:
                    self.arestas.append((v1, v2))
            else:
                if (v1, v2) not in self.arestas and (v2, v1) not in self.arestas:
                    self.arestas.append((v1, v2))
        else:
            print("❌ Um ou ambos os vértices não existem.")

    def remover_aresta(self, v1, v2):
        if self.direcionado:
            if (v1, v2) in self.arestas:
                self.arestas.remove((v1, v2))
        else:
            if (v1, v2) in self.arestas:
                self.arestas.remove((v1, v2))
            elif (v2, v1) in self.arestas:
                self.arestas.remove((v2, v1))

    def grau_vertices(self):
        graus = {v: 0 for v in self.vertices}
        for (v1, v2) in self.arestas:
            graus[v1] += 1
            if not self.direcionado:
                graus[v2] += 1
        return graus

    def existe_aresta(self, v1, v2):
        return (v1, v2) in self.arestas or (not self.direcionado and (v2, v1) in self.arestas)

    def vizinhos(self, v):
        viz = set()
        for (v1, v2) in self.arestas:
            if v1 == v:
                viz.add(v2)
            if not self.direcionado and v2 == v:
                viz.add(v1)
        return viz

    def percurso_possivel(self, percurso):
        for i in range(len(percurso) - 1):
            if not self.existe_aresta(percurso[i], percurso[i + 1]):
                return False
        return True

    def __str__(self):
        return f"Vértices: {self.vertices}\nArestas: {self.arestas}"

g = Grafo()


for v in ['A', 'B', 'C', 'D']:
    g.inserir_vertice(v)

g.inserir_aresta('A', 'B')
g.inserir_aresta('B', 'C')
g.inserir_aresta('C', 'D')
g.inserir_aresta('A', 'D')

print(g)
print("Graus:", g.grau_vertices())
print("Existe aresta A → C?", g.existe_aresta('A', 'C'))
print("Vizinhos de B:", g.vizinhos('B'))
print("Percurso A → B → C → D é possível?", g.percurso_possivel(['A','B','C','D']))
