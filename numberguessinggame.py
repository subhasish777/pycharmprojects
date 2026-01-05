
tries=10
actual =33
print("Welcome to the number guessing game, Enter a number between 1 and 50. You have 10 chances")
while(tries>0):


    choice = int(input("Enter your guess number"))
    tries = tries -1
    if choice == actual:
        print(f"Congratulations you guessed it right. The number is {choice}")
        break
    elif choice > actual:
        print("Try a lower number")
        print(f"You have {tries} left")
    elif choice < actual:
        print("Try a higher number")
        print(f"You have {tries} left")
print("Thanks for playing")



