import random
playing = True
number = random.randint(10,20)

print("I will generate a number from 10 to 20, and you have to guess the numbe rone digit at a time.")
print("The game ends when you get 1 hero!")
c=0

while playing:
    guess = int(input("Give me your best guess! \n"))
    c+=1
    if number == guess:
        print("You win the game in",c ,"attempts")
        print("The number was",number)
        break
    else:
        if number>guess:
            print("Guess a higher number, try again. \n")
        else:
            print("Guess a lower number, try again.  \n")
            