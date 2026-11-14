data = input().split(" / ")
n, k = map(int, data[0].split())
a = list(map(int, data[1].split()))

k = k % n

res = a[-k:] + a[:-k] if k != 0 else a

print(*(res))
