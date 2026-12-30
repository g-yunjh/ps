from collections import deque

n = int(input())

arr = deque()
for i in range(n):
    cmd = input()
    cmd = cmd.split()
    if len(cmd) == 1:
        if cmd[0] == 'c':
            print(len(arr))
        elif cmd[0] == 'o':
            if len(arr) == 0:
                print('empty')
            else:
                print(arr[0])
                arr.popleft()

    else:
        arr.append(cmd[1])