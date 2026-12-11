n, k = map(int, input().split())
arr = list(map(int, input().split()))

idx = 0
max_num = sum(arr[idx:idx+k])
tmp =  sum(arr[idx:idx+k])
while idx + k < n:
    tmp -= arr[idx]
    tmp += arr[idx+k]
    max_num = max(tmp, max_num)
    idx += 1
print(max_num)