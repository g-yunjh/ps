arr = list(input().strip())
arr.sort()

d = {}
for i in arr:
    d[i] = d.get(i, 0) + 1

center = ''
half = ''
cnt = 0

for char, count in d.items():
    if count % 2 == 1:
        cnt += 1
        center = char
    half += char * (count // 2)

if cnt > 1:
    print("I'm Sorry Hansoo")
else:
    print(half + center + half[::-1])