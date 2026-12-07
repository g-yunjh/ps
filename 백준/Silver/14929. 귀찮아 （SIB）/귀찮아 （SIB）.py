import sys
input = sys.stdin.readline

n = int(input())
arr = list(map(int, input().split()))

total_sum = sum(arr)
sq_sum = sum(x * x for x in arr)

print((total_sum ** 2 - sq_sum) // 2)