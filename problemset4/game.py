import random

while True:
    try:
        level = int(input("Level: "))
        if level <= 0:
            continue
        else:
            break
    except ValueError:
        continue

number = random.choice(range(1, level+1))
while True:
    try:
        guess = int(input("Guess: "))
        if guess > number:
            print("Too large!")
            continue
        if guess < 1:
            continue
        if guess < number:
            print("Too small!")
        else:
            print("Just right!")
            break
    except ValueError:
        continue
