set1 = {3, 17, 22, 41, 56, 67, 72, 85, 93, 100}
set2 = {17, 41, 85, 12, 29, 47, 63, 78, 91, 99}

#membership

print(72 in set1)

#concatenation not allowed
#python supports mathematical set operations, if you type cast a set from a list the order will be different

#add
set1.add("subhasish")
print(set1)

#remove
set1.remove("subhasish")
print(set1)
 #intersection

common_elements = set1 & set2
print(common_elements)

#union
all_elements = set1.union(set2)
print(all_elements)

#substract
difference = set1-set2
print(difference)

#frozen sets union intersection and difference is allowed

fs1=frozenset({10,20,10,30,40,50,20})

print(fs1, type(fs1))