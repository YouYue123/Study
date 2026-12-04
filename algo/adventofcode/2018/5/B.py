import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = input().rstrip().lstrip()
    def is_react(a: str, b: str):
        return a != b and (a.lower() == b or a == b.lower())
    def get_len(ignore: str):
        st = []
        for c in g:
            if c.lower() == ignore.lower():
                continue
            if st and is_react(st[-1], c):
                st.pop()
            else:
                st.append(c)
        return len(st)
    ans = len(g) + 1
    for i in range(26):
        c = chr(i + ord("a"))
        # print("c:",c,get_len(c))
        ans = min(ans, get_len(c))
    print(ans)
def main():
    solve()

main()