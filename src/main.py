from dados import criar_grafo

g = criar_grafo()

print("Nós:", len(g.nos))
print("Arestas:", sum(len(a) for a in g.saida.values()))
print("Músicas:", len(g.buscar_por_tipo("Musica")))

print("Músicas de Rock:", g.predecessores("Rock", "TEM_GENERO"))
print("Faixas de Thriller:", g.vizinhos("Thriller (álbum)", "CONTEM"))
print("Álbuns de 1975:", g.buscar_por_propriedade("ano", 1975))
print("Caminho Queen -> Nirvana:", g.caminho_mais_curto("Queen", "Nirvana"))

g.salvar("data/musicas.json")  # salva ANTES de qualquer remoção

print("\nDemonstração: adicionar e remover: ")

# Adicionar nó e relação
g.adicionar_no("Let It Be", "Musica")
g.adicionar_relacao("Let It Be", "TEM_GENERO", "Rock")
print("Após adicionar 'Let It Be':", len(g.nos), "nós")
print("Gênero de 'Let It Be':", g.vizinhos("Let It Be", "TEM_GENERO"))

# Remover relação
g.remover_relacao("Let It Be", "TEM_GENERO", "Rock")
print("Após remover a relação:", g.vizinhos("Let It Be"))

# Remover nó (as arestas que apontavam para ele também somem)
g.remover_no("Let It Be")
g.remover_no("Hello")
print("Após remover 2 nós:", len(g.nos), "nós")
print("Faixas de '25':", g.vizinhos("25", "CONTEM"))