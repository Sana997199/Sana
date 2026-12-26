import random

print("Wellcome to gussing game")

while True:
    computer = random.randint(1,100)
    attempts = 0

    while True:
        user_guss = int(input("Enter your guss:"))
        attempts +=1
        if user_guss > computer:
            print("Pleas try a smaller number!")
        elif user_guss < computer:
            print("Pleas try a biger number!")
        else:
            print("Congratulations! you guss it.")
            print("attemt:" ,attempts)
            break
    play_again = input("Do you want to play again? (yes/no):").lower()
    if play_again != "yes":
        print("Tanks for playing! bye")
        break
