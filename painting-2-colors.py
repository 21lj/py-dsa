# https://codeforces.com/problemset/problem/2134/A

t = int(input())


for _ in range(t):
    n, a, b = map(int, input().split())

    if n%2==b%2:
        if n%2 == a%2:
            print('YES')
        elif a<=b:
            print('YES')
        else: 
            print("NO")
    else:
        print("NO")