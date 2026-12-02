import sys


class DirectedEdge:
    # algs4: DirectedEdge — reutilizado sem alterações (apenas __slots__ para economizar memória)
    __slots__ = ("v", "w", "weight")

    def __init__(self, v, w, weight):
        self.v = v
        self.w = w
        self.weight = weight

    def From(self):
        return self.v

    def To(self):
        return self.w


class EdgeWeightedDigraph:
    # algs4: EdgeWeightedDigraph — Bag substituída por lista nativa do Python

    def __init__(self, V):
        self.V = V
        self.E = 0
        self.adj = [[] for _ in range(V)]

    def add_edge(self, e):
        self.adj[e.From()].append(e)
        self.E += 1


class IndexMinPQ:
    # algs4: IndexMinPQ — corrigida (contains, qp em swim/sink/del_min, pop)

    def __init__(self, n):
        self.pq = []
        self.qp = [-1] * n
        self.keys = [None] * n

    def is_empty(self):
        return not self.pq

    def contains(self, i):
        return self.qp[i] != -1

    def insert(self, i, key):
        self.pq.append(i)
        self.qp[i] = len(self.pq) - 1
        self.keys[i] = key
        self.swim(len(self.pq) - 1)

    def change(self, i, key):
        self.keys[i] = key
        self.swim(self.qp[i])

    def del_min(self):
        m = self.pq[0]
        last = self.pq.pop()
        if self.pq:
            self.pq[0] = last
            self.qp[last] = 0
            self.sink(0)
        self.qp[m] = -1
        return m

    def greater(self, i, j):
        return self.keys[self.pq[i]] > self.keys[self.pq[j]]

    def exch(self, i, j):
        self.pq[i], self.pq[j] = self.pq[j], self.pq[i]
        self.qp[self.pq[i]] = i
        self.qp[self.pq[j]] = j

    def swim(self, k):
        while k > 0 and self.greater((k - 1) // 2, k):
            self.exch(k, (k - 1) // 2)
            k = (k - 1) // 2

    def sink(self, k):
        n = len(self.pq)
        while 2 * k + 1 < n:
            j = 2 * k + 1
            if j + 1 < n and self.greater(j, j + 1):
                j += 1
            if not self.greater(k, j):
                break
            self.exch(k, j)
            k = j


class DijkstraSP:
    # algs4: DijkstraSP — infinito real e distâncias inteiras
    

    def __init__(self, g, s):
        self.distTo = [float("inf")] * g.V
        self.edgeTo = [None] * g.V
        self.distTo[s] = 0
        self.pq = IndexMinPQ(g.V)
        self.pq.insert(s, 0)
        while not self.pq.is_empty():
            self.relax(g, self.pq.del_min())

    def relax(self, g, v):
        for e in g.adj[v]:
            w = e.To()
            if self.distTo[w] > self.distTo[v] + e.weight:
                self.distTo[w] = self.distTo[v] + e.weight
                self.edgeTo[w] = e
                if self.pq.contains(w):
                    self.pq.change(w, self.distTo[w])
                else:
                    self.pq.insert(w, self.distTo[w])


def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n, m = int(data[0]), int(data[1])

    # grafo de estados: (v, 0) -> v - 1 | (v, 1) -> v - 1 + n
    g = EdgeWeightedDigraph(2 * n)
    idx = 2
    for _ in range(m):
        a = int(data[idx]) - 1
        b = int(data[idx + 1]) - 1
        c = int(data[idx + 2])
        idx += 3
        g.add_edge(DirectedEdge(a, b, c))              # sem cupom
        g.add_edge(DirectedEdge(a + n, b + n, c))      # cupom já usado
        g.add_edge(DirectedEdge(a, b + n, c // 2))     # usa o cupom

    sp = DijkstraSP(g, 0)            # origem (1, 0)
    print(sp.distTo[2 * n - 1])      # destino (n, 1)


if __name__ == "__main__":
    solve()
