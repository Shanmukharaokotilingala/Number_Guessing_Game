import random
secrete_number = random.randint(1,100)

while True:
    guess = int (input("enter a number between 1 -100 : "))

    if guess  == secrete_number:
        print("you guessed it right ")
        break
    elif guess < secrete_number:
        print("too low try again")
    else:
        print("too high try again")
