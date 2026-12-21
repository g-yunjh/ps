from collections import defaultdict

t = int(input())

for i in range(t):
    n = int(input())
    d = defaultdict(int)
    for i in range(n):
        a, b = map(str,input().split())
        d[b] += 1
    arr = list(d.values())
    ans = 1
    for i in arr:
        ans *= (i + 1)
    print(ans - 1)