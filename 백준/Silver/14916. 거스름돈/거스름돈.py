import sys
input = sys.stdin.readline

n = int(input())


max_5 = n // 5
while True:
    if max_5 == 0 and n % 2 != 0:
        print(-1)
        break
    if (n - max_5 * 5) % 2 == 0:
        print(max_5 + (n - max_5 * 5) // 2)
        break
    else:
        max_5 -= 1

