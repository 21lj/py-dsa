# https://codeforces.com/problemset/problem/2106/A

t=int(input())

for _ in range(t):
    n=int(input())
    a=input().strip()
    ones=a.count('1')

    ans=ones * (n-1) + (n-ones)

    print(ans)