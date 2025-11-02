import random

num_to_guess = random.randint(1,100)
while True:
    try:
        guess=(int(input("Guess a number between 1 and 100 :  ")))
        if  guess > num_to_guess:
            print("Too high")
        elif guess < num_to_guess:
            print("Too low")
        else:
            print("congratulation you guessed the number ")
    except ValueError:
        print("You enter a invalid number ")
