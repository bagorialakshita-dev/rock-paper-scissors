import random

choices = ["rock", "paper", "scissors"]
beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

player = input("Choose rock, paper, or scissors: ").strip().lower()

if player not in choices:
    print("Please choose rock, paper, or scissors.")
else:
    computer = random.choice(choices)
    print(f"The computer chose {computer}.")
    if player == computer:
        print("It's a tie!")
    elif beats[player] == computer:
        print("You win!")
    else:
        print("The computer wins!")
