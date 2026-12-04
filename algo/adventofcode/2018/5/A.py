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
    st = []
    for c in g:
        if st and is_react(st[-1], c):
            st.pop()
        else:
            st.append(c)
    print(''.join(x for x in st))
    print(len(st))
def main():
    solve()

main()