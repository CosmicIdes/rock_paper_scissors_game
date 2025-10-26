import random

choice_list = ["rock", "paper", "scissors"]

user_choice = input("Choose rock, paper, or scissors: \n").lower()

if user_choice not in choice_list:
    print("Please choose from rock, paper, or scissors: \n")
    user_choice = input("Choose rock, paper, or scissors: \n").lower()

computer_choice = random.choice(choice_list)

print(f"You chose '{user_choice}' and the computer chose '{computer_choice}'! \n")

if user_choice == computer_choice:
    print("It's a tie.")
elif (user_choice == "rock" and computer_choice == "scissors") or \
    (user_choice == "scissors" and computer_choice == "paper") or \
    (user_choice == "paper" and computer_choice == "rock"):
    print("You win!")
else:
    print("Sorry, you lose.")
