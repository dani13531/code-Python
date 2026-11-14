n = int(input())
c = 0

for num in range(1, n + 1):
    s = str(num)
    l = len(s)
    nn = sum(int(d) ** l for d in s)
    if num == nn:
        c += 1

print(c)
