# Import necessary modules
import random
import time

# Pick a number between 1 and 100
number = random.randint(1, 100)

def intro():
    global name
    # Declaring name as global so it can be accessed outside the function
    print("May I ask you for your name?")
    name = input("Enter your name: ")
    print("Hello", name + "! We are going to play a game. I am thinking of a number between 1 and 100!")
    print("Can you guess what it is?")
    print("You have only 6 tries!")
    print("Let’s begin!")
    print()
    time.sleep(1)
    print("What is in my mind? Number: {}".format(number))
    time.sleep(1)
    print("Go ahead. Guess!")

def pick():
    guessesTaken = 0

    # If the number of guesses is less than 6
    while guessesTaken < 6:
        time.sleep(1.5)
        guess = input("Guess: ")

        # Check if a number was entered
        try:
            guess = int(guess)

            if guess >= 0 and guess <= 100:
                guessesTaken += 1  # Adds one guess each time the player is wrong

                if guess < number:
                    print("The guess of the number that you have entered is too low!")
                elif guess > number:
                    print("The guess of the number that you have entered is too high!")
                else:
                    # If the guess is right, we are going to jump out of the while block
                    break
            else:
                print("Silly Goose! That number is not in the range!")
                print("Please enter a number between 1 and 100")
        except:
            print("Oops! You need to enter a number. Sorry!")

    if guess == number:
        guessesTaken = str(guessesTaken)
        print("Good job, {}! You guessed my number in {} guess(es)!".format(name, guessesTaken))
    else:
        print("Nope. The number I was thinking of was " + str(number))

playgame = "yes"
while playgame == "y" or playgame == "Y" or playgame == "Yes" or playgame == "yes":
    intro()
    pick()
    playgame = input("Do you want to play again? ")
