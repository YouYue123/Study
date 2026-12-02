import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    pos = { "r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6 }
    program = input()
    cur, ans = "r", 0
    for c in program:
        cur_pos = pos[cur]
        nxt_pos = pos[c]
        diff = nxt_pos - cur_pos
        ans += diff if diff > 0 else diff + 6
        cur = c
    print(ans)
def main():
    solve()

main()