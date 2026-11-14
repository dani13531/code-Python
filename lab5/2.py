n = int(input())
i = 0
j = 1
m = 0
a = "#"
for i in range(n):
    print(a.center(n*3,' '))
    a = a + "##"
    i = i + 1
    m = m + 1
print('#'.center(n*3, ' '))