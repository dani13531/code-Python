card = input()
digits = [int(d) for d in card]
total = 0

for i, d in enumerate(digits, start=1):
    if i % 2 == 0:
        total += d
    else:
        prod = d * 2
        if prod > 9:
            prod -= 9
        total += prod

if total % 10 == 0:
    print("Корректный номер")
else:
    print("Некорректный номер")
