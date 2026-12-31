a, k = map(int, input().split())

rem = 0
visited = set()
cnt = 0

while True:
  cnt += 1
  rem = (rem * 10 + a) % k

  if rem == 0:
    print(cnt)
    break

  if rem in visited:
    print(-1)
    break


  visited.add(rem)