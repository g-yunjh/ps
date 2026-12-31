import math

n, m, k = map(int, input().split())


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3, int(math.isqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

arr = []
for i in range(m):
    if is_prime(i+1) == True:
        arr.append(i+1)

cnt = 0
for i in arr:
    if i % n == k + 1:
        cnt += 1
print(cnt)