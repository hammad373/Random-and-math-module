import random
while True:
    uaction = input("Enter a choice(rock, paper, scissors): ")
    L =["rock", "paper", "scissors"]
    caction = random.choice(L)
    print(f"\nYouchose{uaction}, computer chose {caction}. \n")
    if uaction == caction:
        print(f"Both players selected {uaction}. It's a tie!")
    elif uaction == "rock":
        if caction == "scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose!")
    elif uaction == "paper":
        if caction == "rock":
            print("Paper covers rock! You win!")
        else:
            print("Scissors cuts paper! You lose.")
    elif uaction == "scissors":
        if caction == "paper":
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")
    again = input ("Play again? (y/n):")
    if again != "y":
        break
    