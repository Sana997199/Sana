
import random

print("Welcome to Rock Paper Scissors!")
print("Lets play!")

user_score = 0
computer_score = 0
choices = ["rock", "paper", "scissors"]

while True:

    user = input("Chose rock, paper, or scissors:").lower()
    
    while user not in choices:
        print("Invalid choice!, please try again.")
        user = input("Chose rock, paper, or scissors:").lower()
        
        computer = random.choice(choices)
        print("Computer chose:", computer)
        if user == computer:
            esult = "Tie!"
        elif (user == "rock" and computer == "scissors") or (user == "paper" and computer == "rock") or (user == "scissors" and computer == "paper"):
            user_score += 1
            esult = " You win" 
    else:
        computer_score += 1
        result = "Computer win"
        print(result)
        print("You:" , user_score)
        print("Computer:" , computer_score)
        
        while True :
            play_again = input("Do you want to play again? (yes/no):").lower().strip()
            if play_again == "yes":
                break
            elif play_again == "no":
                print("Thanks for play game")
                exit()
            else:
                print("Invalid choice")
