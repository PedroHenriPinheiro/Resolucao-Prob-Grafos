# Marco 4 — Adaptação e integração

## 1. Reutilização e Modificação das Estruturas de Referência `(algs4)`

A solução foi desenvolvida em Python, a partir da implementação de referência `algs4-py` disponibilizada na disciplina (`bag.py`, `directed_edge.py`, `edge_weighted_digraph.py`, `index_min_pq.py` e `dijkstra_sp.py`). As classes necessárias foram integradas em um único arquivo (`src/main.py`), mantendo no repositório todas as dependências diretas. O código não importa nada além de `sys`.

## 1.1. `DirectedEdge`

**Status no Projeto:** Reutilizado.

**Justificativa e Adaptações:** Representa cada transição do grafo de estados (`From()`, `To()`, `weight`). Foi adicionado apenas `__slots__` para reduzir a memória, já que são criadas até `3m = 600.000` arestas. Os métodos `__str__`, `__lt__` e `__gt__` foram omitidos, pois não são usados pelo Dijkstra.

## 1.2. `EdgeWeightedDigraph`

**Status no Projeto:** Reutilizado e Adaptado.

**Justificativa e Adaptações:** Recebe `2n` vértices, um para cada estado `(v, cupom)`. A coleção `Bag` (lista encadeada) foi substituída por listas nativas do Python `(list[list])`, que reduzem o overhead de criação de nós e de iteração. O construtor que lia o grafo de arquivo foi omitido, porque a leitura da entrada é feita em `solve()` (seção 2).

**Efeito na ordem de iteração:** o `Bag` insere cada aresta no início da lista encadeada, então `for e in g.adj[v]` percorria as arestas na ordem **inversa** à de inserção, como usado na seção 3 do Marco 3. Com `list`, a ordem passa a ser a **de inserção**. Na instância do Marco 2:

| Índice | `g.adj[v]` com `Bag` (Marco 3) | `g.adj[v]` com `list` (Marco 4) |
|:------:|--------------------------------|---------------------------------|
| 0 | 0→5 (3), 0→2 (7), 0→4 (1), 0→1 (3) | 0→1 (3), 0→4 (1), 0→2 (7), 0→5 (3) |
| 1 | 1→3 (2), 1→0 (5), 1→5 (0), 1→2 (1) | 1→2 (1), 1→5 (0), 1→0 (5), 1→3 (2) |
| 3 | 3→5 (7), 3→4 (3) | 3→4 (3), 3→5 (7) |
| 4 | 4→3 (5), 4→5 (1) | 4→5 (1), 4→3 (5) |

Essa troca não altera o resultado. O Dijkstra relaxa **todas** as arestas de `v` antes de remover o próximo vértice, então a ordem dentro de `g.adj[v]` muda apenas a arrumação interna do heap, nunca o menor `distTo` de cada estado. Executando `src/main.py` sobre a mesma instância:

| Iteração | Removido | `distTo[0..5]` | `pq.pq` no Marco 3 (`Bag`) | `pq.pq` no Marco 4 (`list`) |
|:--------:|:--------:|----------------|----------------------------|-----------------------------|
| 1 | 0 | [0, 3, 7, inf, 1, 3] | [4, 1, 5, 2] | [4, 1, 2, 5] |
| 2 | 4 | [0, 3, 7, 6, 1, 2] | [5, 3, 1, 2] | [5, 1, 2, 3] |
| 3 | 5 | [0, 3, 7, 6, 1, 2] | [1, 3, 2] | [1, 3, 2] |
| 4 | 1 | [0, 3, 4, 5, 1, 2] | [2, 3] | [2, 3] |
| 5 | 2 | [0, 3, 4, 5, 1, 2] | [3] | [3] |
| 6 | 3 | [0, 3, 4, 5, 1, 2] | [] | [] |

A ordem de remoção (0, 4, 5, 1, 2, 3), os valores de `distTo` e o resultado `2` são os mesmos do rastreamento do Marco 3.

## 1.3. `IndexMinPQ`

**Status no Projeto:** Reutilizado e Corrigido.

**Justificativa e Adaptações:** Foram aplicadas as correções identificadas no Marco 3:

- `contains(i)` passou a consultar `qp[i] != -1`. O original procurava o índice dentro de `keys`, que guarda distâncias, e podia dar falso positivo.
- `swim` e `sink` passaram a atualizar o vetor inverso `qp` a cada troca. As duas linhas de atualização do Marco 3 (seção 6.3) foram reunidas no método `exch(i, j)`, usado pelos dois, que troca as posições no heap e corrige `qp` dos dois vértices. Sem isso, `change()` alterava o vértice errado do heap.
- `del_min` passou a usar `pop()` em O(1) e a atualizar `qp` do elemento levado à raiz. O original usava `pq[:-1]`, que copia a lista a cada remoção.

Além das correções, houve uma simplificação:

- `change(i, key)` passou a chamar só `swim`. O original chamava `sink` e depois `swim`, para aceitar chave maior ou menor. Como explicado no Marco 3 (seção 6.3), no Dijkstra a chave só diminui (`relax` só chama `change` quando encontra uma distância menor), então o `sink` nunca move o elemento e foi removido.
- Os métodos `delete`, `decrease_key`, `min` e `size` foram omitidos, pois o `DijkstraSP` não os usa.

## 1.4. `DijkstraSP`

**Status no Projeto:** Reutilizado e Adaptado.

**Justificativa e Adaptações:** O algoritmo (`relax` e o laço com a fila de prioridade) foi mantido. O `POSITIVE_INFINITY = 999999.0` foi trocado por `float("inf")`, porque um único voo pode custar até `10⁹`.

As distâncias passaram a ser inteiras: a origem começa com `distTo[s] = 0` em vez de `0.0`. No original, o `0.0` faz todas as somas virarem `float` e a resposta sai como `2.0`, enquanto o CSES espera o inteiro `2`. Inteiros do Python também não perdem precisão para custos até `(n - 1) · 10⁹ ≈ 10¹⁴`.

Os métodos `has_path_to` e `path_to` foram omitidos, pois o problema pede apenas o custo. O vetor `edgeTo` foi mantido: ele não entra na resposta, mas guarda a árvore de caminhos mínimos e permite reconstruir a rota ótima, como feito na seção 5 do Marco 3.

## 2. Integração com o Problema

O `solve()` lê toda a entrada de uma vez com `sys.stdin.buffer.read().split()` (como no T2) e monta o grafo de estados definido nos Marcos 2 e 3. Para cada voo `a → b` de custo `c`, são criadas três arestas, na mesma ordem da seção 1 do Marco 3:

| Transição | Índices | Custo |
|---|---|---|
| `(a, 0) → (b, 0)` | `a-1 → b-1` | `c` |
| `(a, 1) → (b, 1)` | `a-1+n → b-1+n` | `c` |
| `(a, 0) → (b, 1)` | `a-1 → b-1+n` | `c // 2` (cupom) |

O `DijkstraSP` é executado a partir do índice `0` (estado `(1, 0)`), e a resposta é `distTo[2n - 1]` (estado `(n, 1)`).

## 3. Execução Reproduzível

**Linguagem:** Python 3 (testado com CPython 3.13 e PyPy 7.3 / Python 3.9)

Na pasta `T3`:

```bash
python3 src/main.py < dados/casos-de-teste.txt
```

**Entrada:**

```text
3 4
1 2 3
2 3 1
1 3 7
2 1 5
```

**Saída Esperada:**

```text
2
```

A saída produzida foi `2`, igual ao resultado do Marco 2 e ao `distTo[5]` do rastreamento do Marco 3. Como mostrado na seção 1.2, apenas a arrumação interna do heap difere do rastreamento, por causa da troca do `Bag` por `list`.
