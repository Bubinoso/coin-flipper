import random
restart = True
headstails = {1:"Heads", 2:"Tails"}

while restart == True:
    play = input("Welcome to Heads or Tails, wanna play? (y/n): ")
    if play.lower() == "y":
        restart = True
        choose = int(input("Choose your choice: 1 for Heads, 2 for Tails: "))
        face = random.randint(1,2)

        print("And the coin flipped: " + headstails[face])

        if choose != 1 and choose != 2:
            print("Error... Choose 1 for heads or 2 for tails!")
            break
        elif choose == face:
            print("You won, congratulations!")
        else:
            print("You lose. Im sorry")

    elif play.lower() == "n":
        restart = False

    else:
        print("Please, choose y/n")
