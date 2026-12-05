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
            # print(cur_str, from_str, to_str)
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
    n = len(commands)
    ans = set()
    ans.add(0)
    # command_1, command_2, command_3 = "[9]", "[*9]", "[1->9]"
    # cur = 0
    # cur = act(command_1, cur)
    # cur = act(command_2, cur)
    # cur = act(command_3, cur)
    # print(command_1, command_2, command_3, "cur:", cur)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                command_1, command_2, command_3 = commands[i], commands[j], commands[k]
                cur = 0
                cur = act(command_1, cur)
                cur = act(command_2, cur)
                cur = act(command_3, cur)
                # print(command_1, command_2, command_3, "cur:", cur)
                ans.add(cur)
        
    print(sum(ans))

def main():
    solve()

main()