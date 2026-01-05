'''def student_details(sid , sname, *marks):  #*args
    percent= sum(marks)/len(marks)
    print(f"{sname} with id {sid} has scored {percent} percent")


student_details(1, "John" , 100,100,100,100)
student_details(55, "Neha" , 45,155,33,1022)
'''

#keyword arguments **args , you have to proivide a keyword argument ex a=10, which returns a dictionary

def student_details(sid , sname, *extra , **marks):  #**args should be the last argument in the function
    if len(marks) == 0:

        print(f"The student {sname} did not attend the exam")
    else :
        percent= sum(marks.values()) / len(marks)
        print(f"{sname} with id {sid} has scored {percent} percent and does {extra}")


student_details(1, "John",'Tennis','Badminton' , sub1=100,sub2= 100,sub3=100,sub4=100)
student_details(2, "Doe" , 'Volleyball', 'Lacrose' , sub1=50,sub2= 60,sub3=70,sub4=80)
