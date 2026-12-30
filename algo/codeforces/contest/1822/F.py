import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from math import inf
from types import GeneratorType
from bisect import bisect_left, bisect_right
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD + 10 ** 9 + 3
def solve():
    n, k, c = map(int, input().split())
    # print("n:", n, "k:", k, "c:", c)
    g = [[] for _ in range(n)]
    for _ in range(n - 1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        g[u].append(v)
        g[v].append(u)
    order, parent = [0], [-1] * n
    for u in order:
        for v in g[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
    # print("order:", order)
    down_a, down_b, son = [0] * n, [-INF] * n, [-1] * n
    for i in range(n - 1, -1, -1):
        u = order[i]
        v = parent[u]
        if v != -1:
            cur = down_a[u] + 1
            if cur >= down_a[v]:
                down_a[v], down_b[v] = cur, down_a[v]
                son[v] = u
            else:
                if cur >= down_b[v]:
                    down_b[v] = cur
    # print("down_a:", down_a)
    # print("down_b:", down_b)
    up, cost = [-INF] * n, [INF] * n
    cost[0] = 0
    for i in range(1, n):
        u = order[i]
        v = parent[u]
        best = down_a[v] if son[v] != u else down_b[v]
        up[u] = 1 + max(up[v], best)
        # print("u:", u, "v:", v, "cost[v]", cost[v], "c:", c)
        cost[u] = min(cost[u], cost[v] + 1)
    # print("up:", up)
    ans = 0
    # print("cost:", cost)
    for u in range(n):
        profit = max(down_a[u], up[u]) * k - cost[u] * c
        ans = max(ans, profit)
    print(ans)



def main():
    T = int(input())
    for _ in range(T):
        solve()

main()