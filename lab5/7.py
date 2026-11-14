print("Введите email")
email = input()
print("Введите пароль")
password = input()

email_errors = ""
password_errors = ""

if email.count("@") != 1:
    email_errors += "  x неверное количество @\n"

if "@" in email:
    at_index = email.find("@")
    if "." not in email[at_index:]:
        email_errors += "  x нет точки после @\n"
else:
    email_errors += "  x нет точки после @\n"

if email.startswith("@") or email.startswith(".") or email.endswith("@") or email.endswith("."):
    email_errors += "  x начинается или заканчивается на @ или .\n"

if not (6 <= len(email) <= 30):
    email_errors += "  x неверная длина (должна быть от 6 до 30 символов)\n"

if len(password) < 8:
    password_errors += "  x слишком короткий\n"

has_digit = False
for char in password:
    if char.isdigit():
        has_digit = True
        break
if not has_digit:
    password_errors += "  x нет цифры\n"

has_upper = False
for char in password:
    if char.isupper() and char.isascii():
        has_upper = True
        break
if not has_upper:
    password_errors += "  x нет заглавной буквы\n"

has_lower = False
for char in password:
    if char.islower() and char.isascii():
        has_lower = True
        break
if not has_lower:
    password_errors += "  x нет строчной буквы\n"

has_spec = False
spec_chars = "!@#$%^&*"
for char in password:
    if char in spec_chars:
        has_spec = True
        break
if not has_spec:
    password_errors += "  x нет спецсимвола\n"

if email_errors == "":
    print(f"Email: {email} -> OK")
else:
    print(f"Email: {email} ->")
    print(email_errors.strip())

if password_errors == "":
    print(f"Пароль: {password} -> OK")
else:
    print(f"Пароль: {password} ->")
    print(password_errors.strip())
