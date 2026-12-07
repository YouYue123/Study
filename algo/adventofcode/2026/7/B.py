import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from enum import Enum

input = sys.stdin.readline
MOD = 10 ** 9 + 7

class UF:
    parent: [int]
    size: [int]
    off: [tuple]
    cnt: int

    def __init__(self, n: int):
        self.parent = [i for i in range(n)]
        self.size = [1 for _ in range(n)]
        self.off = [(Fr(0), Fr(0)) for _ in range(n)] 
        self.cnt = n

    def unite(self, x: int, y: int, d) -> bool:
        parent_x = self._find_parent(x)
        parent_y = self._find_parent(y)
        if parent_x == parent_y:
            return False
        # pos[parent_x] - pos[parent_y] = off[y] + d - off[x]
        dx = self.off[y][0] + d[0] - self.off[x][0]
        dy = self.off[y][1] + d[1] - self.off[x][1]
        if self.size[parent_x] > self.size[parent_y]:
            self.parent[parent_y] = parent_x
            self.off[parent_y] = (-dx, -dy)      
            self.size[parent_x] += self.size[parent_y]
        else:
            self.parent[parent_x] = parent_y
            self.off[parent_x] = (dx, dy)
            self.size[parent_y] += self.size[parent_x]
        self.cnt -= 1
        return True

    def _find_parent(self, x: int):
        if x == self.parent[x]:
            return x
        p = self.parent[x]
        root = self._find_parent(p)
        self.off[x] = (self.off[x][0] + self.off[p][0], self.off[x][1] + self.off[p][1])
        self.parent[x] = root
        return root

    def is_connect(self, x: int, y: int):
        return self._find_parent(x) == self._find_parent(y)


def solve():
    lines = [line.split() for line in sys.stdin if line.strip()]
    idx = {"ORIGIN": 0}
    def get_id(name):
        if name not in idx:
            idx[name] = len(idx)
        return idx[name]
    for p in lines:
        get_id(p[0])
        if p[-2] == "from":
            get_id(p[-1])
        elif p[2] != "at":
            get_id(p[3]); get_id(p[5])

    uf = UF(len(idx))
    ORIGIN = 0
    triples = []
    for p in lines:
        if p[2] == "at":          
            uf.unite(idx[p[0]], ORIGIN, tuple(map(Fr, p[3].split(","))))
        elif p[-2] == "from": 
            uf.unite(idx[p[0]], idx[p[-1]], tuple(map(Fr, p[2].split(","))))
        else:                          
            triples.append((idx[p[0]], idx[p[3]], idx[p[5]]))

    h = Fr(1, 2)
    changed = True
    while changed:
        changed = False
        groups = {}  
        for m, a, b in triples:
            for o, terms in [
                (m, [(h, a), (h, b)]),  
                (a, [(2, m), (-1, b)]), 
                (b, [(2, m), (-1, a)]),  
            ]:
                coef, cx, cy = {}, Fr(0), Fr(0)
                for c, n in terms:
                    r = uf._find_parent(n)
                    coef[r] = coef.get(r, 0) + c
                    cx += c * uf.off[n][0]
                    cy += c * uf.off[n][1]
                shape = tuple(sorted((r, c) for r, c in coef.items() if c != 0))

                if len(shape) == 1 and shape[0][1] == 1:
                    changed |= uf.unite(o, shape[0][0], (cx, cy))
                elif shape in groups:
                    o2, cx2, cy2 = groups[shape]
                    changed |= uf.unite(o, o2, (cx - cx2, cy - cy2))
                else:
                    groups[shape] = (o, cx, cy)

    for name in ("SHOVEL", "X"):
        i = idx.get(name)
        if i is None or not uf.is_connect(i, ORIGIN):
            print(name, "unknown")
            continue
        x = uf.off[i][0] - uf.off[ORIGIN][0]
        y = uf.off[i][1] - uf.off[ORIGIN][1]
        print(name, f"{x},{y}")


solve()