# raising exception by ourselves


age = int(input("Enter your age "))


if age < 0:
    raise ValueError(" Age cannot be negative") #raise a value error with a message

elif age >=18:
    print("You can vote")

else:
    print("You cannot vote")


