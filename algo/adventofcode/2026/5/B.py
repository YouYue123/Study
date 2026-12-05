import sys
from collections import defaultdict, Counter, deque
from heapq import heapify, heappop, heappush, heappushpop, heapreplace
from itertools import pairwise
from math import inf
from types import GeneratorType

input = sys.stdin.readline
MOD = 10 ** 9 + 7

def solve():
    g = [ line.rstrip() for line in sys.stdin.readlines() ]
    assert(len(g) == 1)
    commands = g[0].split(" ")
    def act(command: str, cur: int) -> int:
        ans = 0
        if "*" in command:
            ans = cur * int(command[2:-1])
        elif "oct" in command:
            ans = int(oct(cur)[2:])

        elif "bksp" in command:
            ans = cur // 10
        elif "/" in command:
            ans = cur // int(command[2 : -1])
        elif "->" in command:
            cur_str, from_str, to_str = str(cur), command[1:2], command[4:5]
            tmp = ""
            cur_str = cur_str.replace(from_str, to_str)
            ans = int(cur_str)
        else:
            num =  int(command[1:-1])
            if cur == 0:
                ans = num
            else:
                ans = cur * 10 + num
        return ans
    # print(act("[oct]", 8))
    ans = set()
    st = [0]
    while st:
        cur = st.pop()
        for command in commands:
            nxt = act(command, cur)
            if nxt > 9999 or nxt in ans:
                continue
            ans.add(nxt)
            st.append(nxt)
    print(sum(ans))

def main():
    solve()

main()