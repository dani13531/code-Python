import random
i = 0
l = []
while True:
    l.append(random.choice(['O','P']))
    print(l[i], ' ', end='')
    i += 1
    if i > 3:
        if l[i-3] == l[i-2] ==l[i-1]:
            print("Попыток: ", i)
            break
        