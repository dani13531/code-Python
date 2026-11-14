data = input().split(" / ")
n = int(data[0])

for i in range(1, n + 1):
    word = data[i]
    if len(word) > 10:
        print(f"{word[0]}{len(word) - 2}{word[-1]}")
    else:
        print(word)
