import random
number = random.randint(1, 100)
attempts = 0

while True:
    try:
        x = int(input("Input a number between 1 and 100: "))

    except ValueError:
        print("Please enter an integer.")
        continue

    if x < 1 or x > 100:
        print("Please enter a number between 1 and 100.")
        continue
    
    attempts += 1
    if x < number:
        print("It's low. Try again")
    elif x > number:
        print("It's high. Try again")
    else:
        print("Correct!!")
        print("Attempts: ", attempts)
        break
