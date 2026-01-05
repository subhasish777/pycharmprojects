import random


print(random.random())#prints float numbers between 0 and 1

print(random.randint(10,15)) #prints random integer between a and b

l1= [3,4,1,6,8,2]

print(random.choice(l1))
#shuffle

print(random.shuffle(l1))

print(l1)
