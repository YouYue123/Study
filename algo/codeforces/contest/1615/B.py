import sys

input = sys.stdin.readline
MOD = 10 ** 9 + 7
MAX_N = (10 ** 5) * 2 + 1
MAX_BIT = MAX_N.bit_length()
pre = [[0] * (MAX_N + 1) for _ in range(MAX_BIT)]
for b in range(MAX_BIT):
    for num in range(MAX_N):
        pre[b][num + 1] = pre[b][num] + ((num >> b) & 1)
        # if b == 0 and num == 3:
        #     print(pre[b][num])
        #     print((num >> b) & 1)
        #     print(pre[b][num] + (num >> b) & 1)
        #     print(pre[b][num + 1])

def solve():
    l, r = map(int, input().split())
    best = 0
    for b in range(MAX_BIT):
        best = max(best, pre[b][r + 1] - pre[b][l])
    # 00
    # 01
    # 10
    # 11
    # print(pre[0][3])
    print(r - l + 1 - best)

def main():
    T = int(input())
    for _ in range(T):
        solve()

main()