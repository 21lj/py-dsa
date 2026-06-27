# https://codeforces.com/problemset/problem/2132/A

t = int(input())

for _ in range(t):
    n = int(input())
    ans_str = input()
    n1=int(input())
    charcters=input()
    order=input()

    for ch, odr in zip(charcters, order):
        if odr == 'D':
            ans_str += ch
        elif odr == 'V':
            ans_str = ch+ans_str
    
    print(ans_str)
