# Marco 4 — Adaptação e integração

## 1. Reutilização e Modificação das Estruturas de Referência `(algs4)`

A solução foi desenvolvida em Python, a partir da implementação de referência `algs4-py` disponibilizada na disciplina. As classes necessárias foram integradas em um único arquivo (`src/main.py`), mantendo no repositório todas as dependências diretas.

## 1.1. `DirectedEdge`

**Status no Projeto:** Reutilizado.

**Justificativa e Adaptações:** Representa cada transição do grafo de estados (`From()`, `To()`, `weight`). Foi adicionado apenas `__slots__` para reduzir a memória, já que são criadas até `3m = 600.000` arestas.

## 1.2. `EdgeWeightedDigraph`

**Status no Projeto:** Reutilizado e Adaptado.

**Justificativa e Adaptações:** Recebe `2n` vértices, um para cada estado `(v, cupom)`. A coleção `Bag` (lista encadeada) foi substituída por listas nativas do Python `(list[list])`, que reduzem o overhead de criação de nós e de iteração.

## 1.3. `IndexMinPQ`

**Status no Projeto:** Reutilizado e Corrigido.

**Justificativa e Adaptações:** Foram aplicadas as correções identificadas no Marco 3:

- `contains(i)` passou a consultar `qp[i] != -1`. O original procurava o índice dentro de `keys`, que guarda distâncias, e podia dar falso positivo.
- `swim` e `sink` passaram a atualizar o vetor inverso `qp` a cada troca, por meio do método `exch`. Sem isso, `change()` alterava o vértice errado do heap.
- `del_min` passou a usar `pop()` em O(1) e a atualizar `qp` do elemento levado à raiz. O original usava `pq[:-1]`, que copia a lista a cada remoção.

## 1.4. `DijkstraSP`

**Status no Projeto:** Reutilizado e Adaptado.

**Justificativa e Adaptações:** O algoritmo (`relax` e o laço com a fila de prioridade) foi mantido. O `POSITIVE_INFINITY = 999999.0` foi trocado por `float("inf")`, porque um único voo pode custar até `10⁹`. As distâncias passaram a ser inteiras. Os métodos `has_path_to` e `path_to` foram omitidos, pois o problema pede apenas o custo.

## 2. Integração com o Problema

O `solve()` monta o grafo de estados definido nos Marcos 2 e 3. Para cada voo `a → b` de custo `c`, são criadas três arestas:

| Transição | Índices | Custo |
|---|---|---|
| `(a, 0) → (b, 0)` | `a-1 → b-1` | `c` |
| `(a, 1) → (b, 1)` | `a-1+n → b-1+n` | `c` |
| `(a, 0) → (b, 1)` | `a-1 → b-1+n` | `c // 2` (cupom) |

O `DijkstraSP` é executado a partir do índice `0` (estado `(1, 0)`), e a resposta é `distTo[2n - 1]` (estado `(n, 1)`).

## 3. Execução Reproduzível

**Linguagem:** Python 3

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

A saída produzida foi `2`, igual ao resultado do Marco 2 e ao rastreamento do Marco 3.
