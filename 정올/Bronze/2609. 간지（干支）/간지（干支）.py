n = int(input())

a = [i for i in 'ABCDEFGHIJKL']
b = [str(i) for i in range(10)]

print(a[((n-2013) % 12 + 5) % 12]+b[((n - 2013) % 10 - 1) % 10])
