text = input()
word = input()

i = 0
j = 0

while i < len(text) and j < len(word):
    if text[i] == word[j]:
        j += 1
    i += 1

print(j == len(word))