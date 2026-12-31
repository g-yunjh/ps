n = int(input())
tmp = str(input())
a = [int(i) for i in tmp]
a.reverse()

st = []

ans = []
cnt  = 1
while len(a) != 0:
    if len(st) == 0:
        st.append(a[-1])
        a.pop()
        ans.append('push')
    elif a[-1] == cnt:
        a.pop()
        ans.append('push')
        ans.append('pop')
        cnt += 1
    elif st[-1] == cnt:
        st.pop()
        ans.append('pop')
        cnt += 1
    elif st[-1] < a[-1]:
        ans = -1
        break
    elif st[-1] > a[-1]:
        st.append(a[-1])
        a.pop()
        ans.append('push')

if ans != -1 and len(st) != 0:
    for i in range(len(st)):
        ans.append('pop')

if ans == -1:
    print(-1)
else:
    for i in ans:
        print(i)
