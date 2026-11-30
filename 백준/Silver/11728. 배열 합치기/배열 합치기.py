import sys
input = sys.stdin.readline

n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
idx_a = 0
idx_b = 0
len_a = len(a)
len_b = len(b)

ans = []
while idx_a < len_a and idx_b < len_b:
    if a[idx_a] < b[idx_b]:
        ans.append(a[idx_a])
        idx_a += 1
    else:
        ans.append(b[idx_b])
        idx_b += 1
if idx_a < len_a:
    for i in range(idx_a, len_a):
        ans.append(a[i])
else:
    for i in range(idx_b, len_b):
        ans.append(b[i])

for i in ans:
    print(i, end = " ")
