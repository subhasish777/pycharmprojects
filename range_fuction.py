#range(start,stop,sequence)

""""
for i in range(1,11,1): #print 1 to 10 , stop element is not included
    print(i)

for i in range(2,11,2):#even numbers
    print(i)

for i in range(3,10,2): #odd numbers
    print(i)


for i in range(10,0,-2): # reverse order
    print(i)
"""
profits = [10,20,5,19,24,34]

for items in range(len(profits)): #getting the index
    print(f"The profits in quater {items+1} is  {profits[items]}")
