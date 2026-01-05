import random


diceface=[1,2,3,4,5,6]
while True :
    user_choice = int(input("1.roll the dice 2. Exit"))
    if user_choice==1:

        print(f"Your number is {random.choice(diceface)}")
    else:
        print("Exiting game")
        break


