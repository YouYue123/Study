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
    n = int(input())
    a = list(map(int, input().split()))
    assert(len(a) == n)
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
            if parent[u] != v:
                parent[v] = u
                order.append(v)
    def get_gain(x: int) -> int:
        return 1 if a[x] == 1 else -1
    down = [0] * n
    for u in range(n):
        down[u] = get_gain(u)
    # print("before down", down)
    for i in range(n - 1, -1, -1):
        u = order[i]
        v = parent[u]
        if v != -1:
            down[v] += max(0, down[u])
    # print("down", down)
    # ans = [0] * n
    # ans[0] = down[0]
    up = [0] * n
    for i in range(1, n):
        u = order[i]
        v = parent[u]
        up[u] = max(up[v], 0) + down[v] - max(0, down[u])
    # print("up", up)
    ans = []
    for u in range(n):
        ans.append(down[u] + max(0, up[u]))
    print(*ans)


def main():
    solve()

main()