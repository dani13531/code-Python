line1 = input()
line2 = input()
line3 = input()

vowels = "аеёиоуыэюяaeiou"

count1 = sum(1 for char in line1.lower() if char in vowels)
count2 = sum(1 for char in line2.lower() if char in vowels)
count3 = sum(1 for char in line3.lower() if char in vowels)

if count1 == 5 and count2 == 7 and count3 == 5:
    print("Хайку")
elif line1 == '' or line2 == '' or line3 == '':
    print("Не хайку, должно быть 3 строки")
else:
    print("Не хайку")
