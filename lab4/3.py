ta=int(input())
ti=int(input())
if ta<30:
    cost = 0
if  30 <= ta < 120:
    cost = 100
if 120 <= ta <300:
    cost = 250
if ta >= 300:
    cost = 500
if 22 <= ti <= 24 or 0 <= ti <= 6:
    cost = cost + cost*0.2

print(int(cost), "Р")