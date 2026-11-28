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