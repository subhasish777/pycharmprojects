"""dictionary= {
    "car": 47,
    "phone": 88,
    "book": 12,
    "laptop": 63,
    "chair": 29,

}

print(dictionary["car"])
#updates value
dictionary["car"] = 999
#adding a value
dictionary["wheat"] = 500
print(dictionary)
"""

#marks dictionary
student1 = {"Math": 78, "Science": 92, "History": 65, "English": 84}
student2 = {"Math": 55, "Biology": 73, "Geography": 88, "English": 61}

#KEYS CANNOT BE DUPLICATE

#can use get() function as well
print(1,student1["Math"])
print(2,student1.get("Math"))
#membership
print(3,"Math" in student2)


student1.update(student2)

print(4,student1) #similar values gets updated with student 2
#pop()

student1.pop("Math")
print(5,student1)

