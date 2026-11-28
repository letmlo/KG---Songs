from grafo import KnowledgeGraph

# (artista, formato, país, gênero, álbum, ano do álbum, [músicas])
DADOS = [
    ("Queen", "banda", "Reino Unido", "Rock", "A Night at the Opera", 1975,
     ["Bohemian Rhapsody", "Love of My Life", "You're My Best Friend"]),
    ("Michael Jackson", "solo", "Estados Unidos", "Pop", "Thriller (álbum)", 1982,
     ["Billie Jean", "Beat It", "Thriller (música)"]),
    ("Pink Floyd", "banda", "Reino Unido", "Rock", "The Dark Side of the Moon", 1973,
     ["Time", "Money", "Us and Them"]),
    ("Legião Urbana", "banda", "Brasil", "Rock", "Dois", 1986,
     ["Eduardo e Mônica", "Tempo Perdido", "Quase Sem Querer"]),
    ("Caetano Veloso", "solo", "Brasil", "MPB", "Transa", 1972,
     ["You Don't Know Me", "Triste Bahia", "Nine Out of Ten"]),
    ("Bob Marley & The Wailers", "banda", "Jamaica", "Reggae", "Exodus (álbum)", 1977,
     ["Exodus (música)", "Jamming", "Three Little Birds"]),
    ("Nirvana", "banda", "Estados Unidos", "Rock", "Nevermind", 1991,
     ["Smells Like Teen Spirit", "Come as You Are", "Lithium"]),
    ("Daft Punk", "dupla", "França", "Eletrônica", "Discovery", 2001,
     ["One More Time", "Digital Love", "Harder, Better, Faster, Stronger"]),
    ("The Beatles", "banda", "Reino Unido", "Rock", "Abbey Road", 1969,
     ["Come Together", "Something", "Here Comes the Sun"]),
    ("Adele", "solo", "Reino Unido", "Pop", "25", 2015,
     ["Hello", "When We Were Young", "Send My Love (To Your New Lover)"]),
]


def _garantir_no(g, id, tipo, **props):
    """Cria o nó só se ainda não existir (países e gêneros se repetem)."""
    if id not in g.nos:
        g.adicionar_no(id, tipo, **props)


def criar_grafo():
    g = KnowledgeGraph()

    for artista, formato, pais, genero, album, ano, musicas in DADOS:
        _garantir_no(g, artista, "Artista", formato=formato)
        _garantir_no(g, pais, "Pais")
        _garantir_no(g, genero, "Genero")
        _garantir_no(g, album, "Album", ano=ano)

        g.adicionar_relacao(artista, "ORIGINARIO_DE", pais)
        g.adicionar_relacao(artista, "LANCOU", album)

        for musica in musicas:
            _garantir_no(g, musica, "Musica")
            g.adicionar_relacao(album, "CONTEM", musica)
            g.adicionar_relacao(musica, "TEM_GENERO", genero)

    return g