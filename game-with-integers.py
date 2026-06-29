# https://codeforces.com/problemset/problem/1899/A

t = int(input())

for _ in range(t):
    n = int(input())

    if n%3==0:
        print("Second")
    else:
        print("First")