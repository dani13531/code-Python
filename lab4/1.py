a = int(input())
b = int(input())
c = int(input())
d = int(input())

l = max(a, c)
r = min(b, d)
if l < r:
    print([l,r], "длина", r - l)
elif l == r:
    print("Точка" , r, "длина 0")
else:
    print("Пересечения нет")