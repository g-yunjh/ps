import sys
input = sys.stdin.readline

arr = []
n = int(input())
for i in range(n):
    arr.append(int(input()))
arr.sort(reverse = True)

arr2 = []
idx = 0
while idx + 3 <= len(arr):
    arr2.append(arr[idx:idx+2])
    idx += 3
if idx < len(arr):
    arr2.append(arr[idx:])

ans = 0
for i in arr2:
    ans += sum(i)
print(ans)