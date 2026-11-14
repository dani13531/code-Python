data = input().split(" / ")
n = int(data[0])
ans = 0

for i in range(1, n + 1):
    p, q = map(int, data[i].split())
    if q - p >= 2:
        ans += 1

print(ans)
