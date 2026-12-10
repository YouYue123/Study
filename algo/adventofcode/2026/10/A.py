import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType
from functools import cache
input = sys.stdin.readline
MOD = 10 ** 9 + 7
INF = MOD
def solve():
    g = [ line.strip() for line in sys.stdin.readlines() ]
    regions = []
    tmp = []
    for r in g:
        if len(r) <= 1:
            regions.append(tmp)
            tmp = []
        else:
            tmp.append(r)
    regions.append(tmp)
    dirs = [ (0, 1), (0, -1), (1, 0), (-1, 0) ]
    def get_dist(cur_g: list[str]):
        q = deque()
        m, n = len(cur_g), len(cur_g[0])
        dist = defaultdict(defaultdict)
        s_coord_to_idx, at_coord_to_idx = {}, {}
        for i in range(m):
            for j in range(n):
                if cur_g[i][j] == "@":
                    q.append(((i, j, 0), (i, j)))
                    dist[(i, j)][(i, j)] = 0
                    at_coord_to_idx[(i, j)] = len(at_coord_to_idx)
                if cur_g[i][j] == "S":
                    s_coord_to_idx[(i, j)] = len(s_coord_to_idx)
        final_dist = [ 
            [ INF ] * len(s_coord_to_idx)
            for _ in range(len(at_coord_to_idx))
        ]
        while q:
            (x, y, d), (o_x, o_y) = q.popleft()
            for d_x, d_y in dirs:
                n_x, n_y, n_d = x + d_x, y + d_y, d + 1
                if n_x < 0 or n_x >= m or n_y < 0 or n_y >= n:
                    continue
                if (n_x, n_y) in dist[(o_x, o_y)] or cur_g[n_x][n_y] == "#":
                    continue
                if cur_g[n_x][n_y] == "S":
                    s_idx, at_idx = s_coord_to_idx[(n_x, n_y)], at_coord_to_idx[(o_x, o_y)]
                    final_dist[at_idx][s_idx] = n_d
                q.append(((n_x, n_y, n_d), (o_x, o_y)))
                dist[(o_x, o_y)][(n_x, n_y)] = n_d
        @cache
        def dfs(i: int, cur_mask: int) -> int:
            if i == len(at_coord_to_idx):
                return 0
            ans = 0
            for j in range(len(s_coord_to_idx)):
                if cur_mask & (1 << j) or final_dist[i][j] == INF:
                    continue
                ans = max(ans, final_dist[i][j] + dfs(i + 1, cur_mask | (1 << j)))
            return ans
        return dfs(0, 0)
    ans = 1
    for region in regions:
        ans *=get_dist(region)
    print(ans)
def main():
    solve()

main()