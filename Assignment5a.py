student = { "Alice": 87, "Bob": 73, "Charlie": 92 ,"Diana": 65 ,"Ethan": 78 ,"Fiona": 89 ,"George": 55 ,"Hannah": 94 ,"Ian": 70, "Julia": 81}

print(type(student))

usr_input= input("Enter Student's name")

if usr_input in student:
    print(f"Marks of {usr_input} is {student[usr_input]}")

else :
    print("Student name is not found")
