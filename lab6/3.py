print('Введите росты учащихся в строю: ', end = '')
l = list(map(int, input().split()))
print('Введите рост Андрея: ', end = '')
x = int(input())
for i in range(len(l)):
    if x > l[i]:
        print(i+1)
        break