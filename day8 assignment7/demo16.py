#Create a class Student with name.
#Create a class Classroom that stores a list of students.
#Add a method to display all student names.
class Student :
    def __init__(self,name):
    
         self._name=name
         

class Classroom :
    def __init__(self):
        self._student=[]

    def add_student(self,s)  :  
        self._student .append(s)
           
    def output_details(self):
         for s in self._student:
            print(s._name)
c1=Classroom()             
n=int(input("enter the numbers of student : "))  
for i in range(n):
        name=input("enter the student name : ")
        s=Student(name) 
        c1.add_student(s)
                    

print(f"\nstudent name :")
c1.output_details()           

