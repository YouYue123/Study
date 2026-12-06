import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD
def solve():
    s = [ x.rstrip().lstrip().split("-") for x in sys.stdin.readlines() ]
    g = defaultdict(list)
    for u_str, v_list_str in s:
        u = int(u_str)
        for v_str in v_list_str.split(","):
            v = int(v_str)
            g[u].append(v)
            g[v].append(u)
    mn_u, mx_u = min(g.keys()), max(g.keys())
    cnt = mx_u - mn_u + 1
    dist = [ [ INF ] * (cnt + 1) for _ in range(cnt + 1) ]
    for u in g:
        q = deque()
        q.append((u, 0))
        dist[u][u] = 0
        while q:
            v, d = q.popleft()
            for nxt in g[v]:
                if dist[u][nxt] > d + 1:
                    dist[u][nxt] = d + 1
                    q.append(( nxt, d + 1 ))
    # print(dist[1][1:])
    def is_mid(v: int) -> bool:
        cnt = defaultdict(int)
        for u in g:
            if u == v:
                continue
            cnt[dist[u][v]] += 1
        ok = True
        for key in cnt:
            if cnt[key] % 2 == 1:
                ok = False
                break
        return ok
    ans = -1
    # print(is_mid(3))
    for u in g:
        if u not in g:
            continue
        if is_mid(u):
            ans = u
    print(ans)



def main():
    solve()

main()