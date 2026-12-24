#Create a class Student with name and marks.
#Add a method to display student details.
class Student :
    def __init__(self):
     self.name=str(input("enter the name:"))
     self.mark=int(input("enter the mark "))

    
    def print_details(self):
       print(f"name: {self.name}")
       print(f"mark: {self.mark}")
s1=Student()
print(f"student details :")
s1.print_details()  
