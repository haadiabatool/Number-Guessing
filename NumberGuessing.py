import random

comGuess=random.randint(2,30)
attempt=0
for i in range(0,2):
    value=str(input("Are you want to play a guessing game?(Yes/NO)").capitalize())
    while(True):
        if value=='Yes':
            num=int(input("Guess the number between 2 to 30:"))
            attempt+=1
            if num>comGuess:
                print("It's High.Guess low.")
            elif num<comGuess:
                print("It is Low. Guess high.")
            else:
                print("You guesses correct number!!!")
                print("Attempt:",attempt)
                break
        else:
            print("Stop!!")
            break