from collections import deque

n, m = map(int, input().split())
q = deque(map(int, input().split()))

cnt = 1
while True:
    if q[0] == max(q):
        if m == 0:
            print(cnt)
            break
        else:
            cnt += 1
        q.popleft()
        n -= 1
        m -= 1
    else:
        if m == 0:
            m = n - 1
        else:
            m -= 1
        q.append(q[0])
        q.popleft()


