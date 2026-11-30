import json
from collections import deque
from dataclasses import dataclass, field


@dataclass
class No:
    id: str
    tipo: str
    props: dict = field(default_factory=dict)


class KnowledgeGraph:
    def __init__(self):
        self.nos: dict[str, No] = {}
        # listas de adjacência
        self.saida: dict[str, list[tuple[str, str]]] = {}    # id -> [(relacao, destino)]
        self.entrada: dict[str, list[tuple[str, str]]] = {}  # id -> [(relacao, origem)]

    # ---------- adicionar ----------
    def adicionar_no(self, id, tipo, **props):
        if id in self.nos:
            raise ValueError(f"Nó '{id}' já existe")
        self.nos[id] = No(id, tipo, props)
        self.saida[id] = []
        self.entrada[id] = []

    def adicionar_relacao(self, origem, relacao, destino):
        if origem not in self.nos or destino not in self.nos:
            raise KeyError("Origem ou destino não existe no grafo")
        if (relacao, destino) not in self.saida[origem]:
            self.saida[origem].append((relacao, destino))
            self.entrada[destino].append((relacao, origem))

    # ---------- remover ----------
    def remover_relacao(self, origem, relacao, destino):
        self.saida[origem].remove((relacao, destino))
        self.entrada[destino].remove((relacao, origem))

    def remover_no(self, id):
        # remove das listas dos vizinhos, sem varrer o grafo inteiro
        for r, d in self.saida[id]:
            self.entrada[d].remove((r, id))
        for r, o in self.entrada[id]:
            if o != id:
                self.saida[o].remove((r, id))
        del self.nos[id]
        del self.saida[id]
        del self.entrada[id]

    # ---------- consultar ----------
    def vizinhos(self, id, relacao=None):
        """Nós para onde 'id' aponta (opcionalmente filtrando pela relação)."""
        return [d for r, d in self.saida[id] if relacao in (None, r)]

    def predecessores(self, id, relacao=None):
        """Nós que apontam para 'id'."""
        return [o for r, o in self.entrada[id] if relacao in (None, r)]

    def buscar_por_tipo(self, tipo):
        return [n.id for n in self.nos.values() if n.tipo == tipo]

    def buscar_por_propriedade(self, chave, valor):
        return [n.id for n in self.nos.values() if n.props.get(chave) == valor]

    def caminho_mais_curto(self, origem, destino):
        """BFS ignorando a direção das arestas. Retorna lista de ids ou None. O(V+E)."""
        if origem not in self.nos or destino not in self.nos:
            return None
        pai = {origem: None}
        fila = deque([origem])
        while fila:
            atual = fila.popleft()
            if atual == destino:
                caminho = []
                while atual is not None:
                    caminho.append(atual)
                    atual = pai[atual]
                return caminho[::-1]
            for v in self.vizinhos(atual) + self.predecessores(atual):
                if v not in pai:
                    pai[v] = atual
                    fila.append(v)
        return None

    # ---------- persistência ----------
    def salvar(self, caminho):
        dados = {
            "nos": [{"id": n.id, "tipo": n.tipo, "props": n.props}
                    for n in self.nos.values()],
            "relacoes": [[o, r, d] for o, arestas in self.saida.items()
                         for r, d in arestas],
        }
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)

    @classmethod
    def carregar(cls, caminho):
        g = cls()
        with open(caminho, encoding="utf-8") as f:
            dados = json.load(f)
        for n in dados["nos"]:
            g.adicionar_no(n["id"], n["tipo"], **n["props"])
        for o, r, d in dados["relacoes"]:
            g.adicionar_relacao(o, r, d)
        return g


if __name__ == "__main__":
    g = KnowledgeGraph()
    g.adicionar_no("Queen", "Artista")
    g.adicionar_no("Rock", "Genero")
    g.adicionar_relacao("Queen", "TEM_GENERO", "Rock")
    print(g.vizinhos("Queen"))                    # ['Rock']
    print(g.predecessores("Rock"))                # ['Queen']
    print(g.caminho_mais_curto("Queen", "Rock"))  # ['Queen', 'Rock']