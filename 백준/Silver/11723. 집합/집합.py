import sys

input = sys.stdin.readline


m = int(input())

s = set()
for i in range(m):
    cmd = input().split()
    if len(cmd) == 1:
        c = cmd[0]
    else:
        c = cmd[0]
        n = int(cmd[1])
    if c == 'add':
        s.add(n)
    elif c == 'remove':
        s.discard(n)
    elif c == 'toggle':
        if n in s:
            s.discard(n)
        else:
            s.add(n)
    elif c == 'check':
        if n in s:
            print(1)
        else:
            print(0)
    elif c == 'all':
        s = set(range(1, 21))
    elif c == 'empty':
        s.clear()

        
