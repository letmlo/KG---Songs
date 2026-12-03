# Knowledge Graph de Músicas
 
Knowledge Graph (grafo de conhecimento) sobre música, implementado do zero em Python, sem bibliotecas externas. O grafo conecta **artistas, países, gêneros, álbuns e músicas** e permite consultas por relação, tipo, propriedade e caminho entre entidades.
 
## Visão geral
 
| Item | Valor |
|---|---|
| Linguagem | Python 3.9+ (apenas biblioteca padrão) |
| Nós | 60 (10 artistas, 10 álbuns, 30 músicas, 5 países, 5 gêneros) |
| Relações | 80 arestas dirigidas, de 4 tipos |
| Persistência | JSON (`data/musicas.json`) |
| Fonte dos dados | Curadoria manual, em `src/dados.py` |
 
## Estrutura do repositório
 
```
KG---Songs/
├── data/
│   └── musicas.json     # grafo serializado (gerado por main.py)
├── relatorio/           # relatório do projeto
├── src/
│   ├── grafo.py         # classe KnowledgeGraph (estrutura e operações)
│   ├── dados.py         # base de conhecimento e construção do grafo
│   └── main.py          # demonstração de consultas, inserções e remoções
├── .gitignore
└── README.md
```
 
## Como executar
 
Na raiz do repositório:
 
```bash
python src/main.py
```
 
O script constrói o grafo, executa as consultas de exemplo, salva o grafo em `data/musicas.json` e demonstra a adição e a remoção de nós e relações. Não há dependências para instalar.
 
Para carregar o grafo já salvo:
 
```python
import sys; sys.path.insert(0, "src")
from grafo import KnowledgeGraph
 
g = KnowledgeGraph.carregar("data/musicas.json")
```
 
## Modelo do grafo (esquema)
 
### Tipos de nó
 
| Tipo | Propriedades | Exemplo |
|---|---|---|
| `Artista` | `formato` (solo, banda, dupla) | Queen |
| `Album` | `ano` | A Night at the Opera (1975) |
| `Musica` | nenhuma | Bohemian Rhapsody |
| `Genero` | nenhuma | Rock |
| `Pais` | nenhuma | Reino Unido |
 
### Tipos de relação
 
| Relação | Origem → Destino | Quantidade |
|---|---|---|
| `ORIGINARIO_DE` | Artista → Pais | 10 |
| `LANCOU` | Artista → Album | 10 |
| `CONTEM` | Album → Musica | 30 |
| `TEM_GENERO` | Musica → Genero | 30 |
 
```
Artista --LANCOU--> Album --CONTEM--> Musica --TEM_GENERO--> Genero
   |
   +--ORIGINARIO_DE--> Pais
```
 
Exemplo, em forma de triplas: `(Queen, LANCOU, A Night at the Opera)`, `(A Night at the Opera, CONTEM, Bohemian Rhapsody)`, `(Bohemian Rhapsody, TEM_GENERO, Rock)`.
 
## Base de conhecimento
 
A base contém 10 artistas de 5 países e 5 gêneros: Queen, Michael Jackson, Pink Floyd, Legião Urbana, Caetano Veloso, Bob Marley & The Wailers, Nirvana, Daft Punk, The Beatles e Adele. Cada artista tem um álbum e cada álbum tem três músicas. Os dados ficam na lista `DADOS` de `src/dados.py`, no formato:
 
```python
(artista, formato, país, gênero, álbum, ano, [músicas])
```
 
Para ampliar a base, basta acrescentar tuplas a essa lista. O código cria cada país e gênero uma única vez (`_garantir_no`) e reaproveita o nó nas demais ocorrências.
 
**Desambiguação:** como o `id` do nó é o próprio nome, entidades homônimas recebem um sufixo. Exemplos: `Thriller (álbum)` e `Thriller (música)`, `Exodus (álbum)` e `Exodus (música)`.
 
## API da classe `KnowledgeGraph`
 
O grafo é um grafo dirigido e rotulado, armazenado com listas de adjacência de saída e de entrada.
 
| Método | Descrição |
|---|---|
| `adicionar_no(id, tipo, **props)` | Cria um nó; erro se o `id` já existir |
| `adicionar_relacao(origem, relacao, destino)` | Cria uma aresta; ignora duplicatas |
| `remover_relacao(origem, relacao, destino)` | Remove uma aresta |
| `remover_no(id)` | Remove o nó e todas as arestas ligadas a ele |
| `vizinhos(id, relacao=None)` | Nós para onde `id` aponta |
| `predecessores(id, relacao=None)` | Nós que apontam para `id` |
| `buscar_por_tipo(tipo)` | Todos os nós de um tipo |
| `buscar_por_propriedade(chave, valor)` | Nós com determinada propriedade |
| `caminho_mais_curto(origem, destino)` | Busca em largura (BFS), ignorando a direção das arestas |
| `salvar(caminho)` / `carregar(caminho)` | Exporta e importa o grafo em JSON |
 
As listas de entrada permitem remover um nó sem varrer o grafo inteiro. A busca de caminho tem complexidade O(V + E).
 
## Exemplos de consulta
 
```python
from dados import criar_grafo
g = criar_grafo()
 
g.predecessores("Rock", "TEM_GENERO")        # músicas de Rock
g.vizinhos("Thriller (álbum)", "CONTEM")     # faixas do álbum Thriller
g.buscar_por_propriedade("ano", 1975)        # álbuns de 1975
g.caminho_mais_curto("Queen", "Nirvana")
```
 
Resultado do último exemplo:
 
```
Queen → A Night at the Opera → Bohemian Rhapsody → Rock
      → Smells Like Teen Spirit → Nevermind → Nirvana
```
 
O caminho mostra uma conexão que não está escrita em nenhum dado: Queen e Nirvana se ligam pelo gênero em comum.
 
## Limitações conhecidas
 
- Base pequena e inserida manualmente, sem importação de fontes externas.
- O gênero é ligado às músicas e herdado do artista; o modelo não representa artistas com vários gêneros nem músicas de gênero diferente do álbum.
- Não há linguagem de consulta (como SPARQL ou Cypher), ontologia formal nem inferência.
- Os identificadores são nomes, o que exige sufixos manuais para homônimos.
- O grafo fica em memória e é salvo como JSON, sem banco de dados.
 
