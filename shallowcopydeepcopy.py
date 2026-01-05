import copy

l1= [1, 19, 20, [10.5,50,100], 500]

l2 = copy.copy(l1)

l1[0]=279
print(l1, id(l1))
print(l2, id(l2)) #l1[0] is not copied to l2 due to difference in adresses

l1[3][0]=555
print(l1, id(l1))
print(l2, id(l2)) #this is copied because the address of the element in the list is same.

#Thats why deep copy

l3=copy.deepcopy(l1)

print(l3,id(l3)) #before
l1[3][0]=525

#after
print(l1, id(l1))
print(l3,id(l3)) #updated value of list element is not updated in l3

