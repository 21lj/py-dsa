# https://codeforces.com/problemset/problem/1933/B

t = int(input())

for _ in range(t):
    n=int(input())
    a = list(map(int, input().split()))
    ans=0
    val = sum(a) % 3

    if val == 0:
        ans=0
    elif val == 2:
        ans=1
    else:
        if any(x%3==1 for x in a):
            ans=1
        else:
            ans=2

    print(ans)
    


