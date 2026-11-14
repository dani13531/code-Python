s = input()
result = ""

for i, char in enumerate(s):
    if char.isupper():
        if i > 0:
            result += "_"
        result += char.lower()
    else:
        result += char

print(result)
