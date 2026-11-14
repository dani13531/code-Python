import random

number = random.randint(1, 100)

while True:
    guess = int(input())
    if guess < number:
        print('Больше')
    elif guess > number:
        print("Меньше")
    else:
        print("Угадал")
        break