s = input()

if not s.endswith("#"):
    print("Ошибка! Отсутствует #")
else:
    encrypted = s[:-1]
    left_part = encrypted[::2]
    right_part = encrypted[1::2][::-1]
    print(left_part + right_part)
