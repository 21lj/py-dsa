# Question: https://codeforces.com/problemset/problem/1956/A

import sys

t = int(sys.stdin.readline())

for i in range(t):
    k, q = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))
    qry = list(map(int, sys.stdin.readline().split()))

    if not a:
        print(*qry)
        continue

    m=min(a)
    limit = m-1

    print(*[min(n, limit) for n in qry])

# max_n = max(qry)
# res = {}

# for n in range(1, max_n+1):
#     players = list(range(n))

#     while True:
#         removed = [False]*len(players)
#         for pos in a:
#             if pos <= len(players):
#                 removed[pos-1]=True 
#         if not any(removed):
#             break
#         players = [p for i, p in enumerate(players) if not removed[i]]
#     res[n]=len(players)
#     print(players)

# print(*[res[n] for n in qry])