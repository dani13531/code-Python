text = "«Сообщение»"
encoded = text.encode('utf-8')
broken_text = encoded.decode('cp1251')
print("Исходное сообщение: ", text)
print("mojibake: ", broken_text)
fixed = (broken_text.encode('cp1251')).decode('utf-8')
print("Восстановленное сообщение: ", fixed)