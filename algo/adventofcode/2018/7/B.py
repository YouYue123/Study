import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
WORKER_LIMIT = 5
BASE = 60
def solve():
    s = [ 
        x.rstrip().lstrip().split("must be finished before step")
        for x in sys.stdin.readlines() 
    ]
    indegree = defaultdict(int)
    node = set()
    g = defaultdict(list)
    for row in s:
        u = str(row[0][-2:]).rstrip().lstrip()
        v = str(row[1][1:2]).rstrip().lstrip()
        node.add(u)
        node.add(v)
        indegree[v] += 1
        g[u].append(v)
    pq, worker, ans, t = [], [], [], 0
    for u in node:
        if indegree[u] == 0:
            heappush(pq, u)
    while pq or worker:
        while pq and len(worker) < WORKER_LIMIT:
            c = heappop(pq)
            heappush(worker, (t + ord(c) - ord("A") + 1 + BASE, c))
        t = worker[0][0]
        while worker and worker[0][0] == t:
            _, cur = heappop(worker)
            ans.append(cur)
            for nxt in g[cur]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    heappush(pq, nxt)
    print(''.join(x for x in ans))
    print(t)


            
def main():
    solve()

main()