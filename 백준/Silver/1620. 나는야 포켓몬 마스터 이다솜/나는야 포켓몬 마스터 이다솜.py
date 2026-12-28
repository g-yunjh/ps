import sys
input = sys.stdin.readline

n, m = map(int, input().split())

d = {}
for i in range(n):
    name = str(input().strip())
    d[name] = i + 1

arr = list(d.keys())
for i in range(m):
    q = str(input().strip())
    if q.isdigit():
        print(arr[int(q) - 1])
    else:
        print(d[q])