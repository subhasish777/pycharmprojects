
try: # put the statements in this block which might throw an error.
    num1 = int(input("enter a number"))
    num2 = int(input("enter another number"))
    result = num1 / num2
except ZeroDivisionError as file_err: #variable file_err represents variable that stores the actual python error
    print("Cannot divide by zero")
    print(file_err)
except ValueError:
    print("number can be a int/float only")

else: #we need to print something in case there is no error in try block , this is the default that gets printed

    print("result is " , result)

finally: #always executed

    print("this is finally block")