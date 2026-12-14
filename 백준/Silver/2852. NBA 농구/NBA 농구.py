n = int(input())
a = 0
b = 0
time = 0
a_cnt = 0
b_cnt = 0

for i in range(n):
    t, s = input().split()
    s = int(s.split(':')[0]) * 60 + int(s.split(':')[1])
    
    if a > b:
        a_cnt += (s - time)
    elif a < b:
        b_cnt += (s - time)
        
    time = s
    if t == '1':
        a += 1
    else:
        b += 1

if a > b:
    a_cnt += (48 * 60 - time)
elif a < b:
    b_cnt += (48 * 60 - time)

for i in [a_cnt, b_cnt]:
    mm = i // 60
    ss = i % 60
    print(f'{mm:02d}:{ss:02d}')