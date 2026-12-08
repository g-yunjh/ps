import sys
input = sys.stdin.readline

a = int(input())
t = int(input())
w = int(input())

arr = []
turn = 1
while len(arr) < t * 2:
    arr.extend([0, 1, 0, 1])
    arr.extend([0] * (turn + 1))
    arr.extend([1] * (turn + 1))
    turn += 1

cnt = 0
cnt_0 = 0
cnt_1 = 0

for shout in arr:
    if shout == 0:
        cnt_0 += 1
    else:
        cnt_1 += 1
    
    if (w == 0 and cnt_0 == t) or (w == 1 and cnt_1 == t):
        print(cnt % a) # 0번째부터 시작하므로 증가시키기 전에 출력
        break
        
    cnt += 1