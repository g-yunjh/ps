n, k = map(int, input().split())
arr = list(map(int, input().split()))

left = 0
right = 0
max_num = 0
count = [0] * 100001

while right < n:
    if count[arr[right]] < k:
        count[arr[right]] += 1
        right += 1
        max_num = max(max_num, right -left)
    else:
        count[arr[left]] -= 1
        left += 1

print(max_num)