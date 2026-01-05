sample_tuple = (42, "राजन", 3.14, True, None, [1, 2], {"a": 1}, (7, 8), b'bytes', 999)
new_tuple = ("सुमन", 88, 3.14, False, None)

""" concatenation repetetion membership count index min max sum
"""
#print(len(sample_tuple))
#print(type(sample_tuple[-2]))

#l1=list(sample_tuple)

#print(l1, type(l1))

t1= sample_tuple+new_tuple
print(sample_tuple)
print(new_tuple)
print(t1)
print( "राजन" in t1)

print(t1.count(None))
print(t1.index(None))
print(min(t1)) #WONT  WORK
print(max(t1)) #WONT  WORK

