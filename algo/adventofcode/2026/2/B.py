import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    p_map = "roygbv"
    program = input()
    cnt = Counter(program)
    rearrange = ""
    for i in range(6, 0, -1):
        c = p_map[i % 6]
        rearrange += c * cnt[c]
    pos = { "r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6 }
    cur, ans = "r", 0
    for c in rearrange:
        cur_pos = pos[cur]
        nxt_pos = pos[c]
        diff = nxt_pos - cur_pos
        ans += diff if diff > 0 else diff + 6
        cur = c
    print(ans)
    # r
def main():
    solve()

main()