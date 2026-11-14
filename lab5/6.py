message = input("Введите сообщение: ")

print("\nМЕНЮ ДЕЙСТВИЙ:")
print("1. Проверка на палиндром")
print("2. Подсчёт гласных")
print("3. Проверка «только цифры»")
print("4. Проверка «только буквы»")
print("5. Переворот строки")
print("6. Верхний регистр")
print("7. Нижний регистр")
print("8. Замена пробелов на _")
print("9. Проверка на email")
print("10. Извлечение домена")
print("11. Выход\n")

choice = int(input("Выберите действие (1-11): "))

if choice == 1:
    clean = "".join(message.split()).lower() #удаляем пробелы и соединяем обратно
    if clean == clean[::-1]: #срез с шагом -1 (переворот строки) и сравнение с исходной
        print("Сообщение является палиндромом!")
    else:
        print("Сообщение не является палиндромом.")

elif choice == 2:
    vowels = "aeiou"
    count = sum(1 for char in message.lower() if char in vowels)
    print(f"Количество гласных: {count}")

elif choice == 3:
    print(message.isdigit())

elif choice == 4:
    print(message.isalpha())

elif choice == 5:
    print(message[::-1])

elif choice == 6:
    print(message.upper())

elif choice == 7:
    print(message.lower())

elif choice == 8:
    print(message.replace(" ", "_"))

elif choice == 9:
    if "@" in message:
        at_index = message.find("@")
        if "." in message[at_index:]:
            print(True)
        else:
            print(False)
    else:
        print(False)
elif choice == 10:
    if "@" in message:
        domain = message.split("@")[1]
        print(domain)
    else:
        print("Символ @ не найден")
elif choice == 11:
    print("Выход из программы.")
else:
    print("Ошибка: неверный номер действия.")
