#default argument
def add (a,b=10,c=10):
    print(f"value of a is {a} value of b is {b} value of c is {c}")
    return a+b+c

#keyword argument 
result = add(c= 50 , a = 100 , b = 25)
print(result)