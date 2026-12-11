import sys
input = sys.stdin.readline

b = str(input())

arr = []
cnt = 0
for i in b:
    if i == "X":
        cnt += 1
    elif i == ".":
        arr.append(cnt)
        cnt = 0
arr.append(cnt)

ans = ""
for i in arr:
    a = i // 4
    ans += '.'
    while i != 0:
        if a == 0 and i % 2 != 0:
            ans = "-1"
            break
        else:
            if (i - a*4) % 2 == 0:
                ans += "AAAA" * a
                ans += "B" * (i - a*4)
                break
            else:
                a -= 1
    if ans == "-1":
        print(int(ans))
        break
if ans != '-1':
    ans = ans[1:]
    print(ans)