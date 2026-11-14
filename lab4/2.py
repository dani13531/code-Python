a = int(input())
b = int(input())
c = int(input())
d = int(input())

l = max(a, c)
r = min(b, d)
if l < r:
    print("YES")
else:
    print("NO")