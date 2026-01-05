import json



s1  = {
    "student1": {"roll": 1, "first_name": "Harry", "last_name": "Potter", "class": 2,
                 "house": "Gryffindor", "strengths": "broom", "Nickname": None},
    "student2": {"roll": 2, "first_name": "Hermione", "last_name": "Granger", "class": 2,
                 "house": "Gryffindor", "strengths": "Chemicals", "Nickname": None},
    "student3": {"roll": 3, "first_name": "Ron", "last_name": "Weasley", "class": 2,
                 "house": "Gryffindor", "strengths": "Chess", "Nickname": None},  # <-- fixed
    "student4": {"roll": 4, "first_name": "Draco", "last_name": "Malfoy", "class": 2,
                 "house": "Gryffindor", "strengths": "broom", "Nickname": None}
}

#dump function

with open("dict-json.json","w") as fh:

    json.dump(s1,fh,indent=4)

#load function
'''
with open("dict-json.json","r") as fh2:
    data = json.load(fh2)
    print(data)
    print(type(data))

'''