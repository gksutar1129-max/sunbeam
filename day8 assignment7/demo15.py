#Create a class Teacher with name.
#Create a class Course that is associated with a Teacher.
#Display course and teacher details.
class Teacher:
    def __init__(self):
        pass
    def input_details(self) :   
        self._name=input("enter  teacher the name :")

    def output_details(self):
        print(f"Teacher name : {self._name}")    

class Course :
    def __init__(self,name="unknown"):

        self._cname=str(input(" enter course name :"))
        self.tea=Teacher()
        self.tea.input_details()

    def output_details(self):
        print(f"course name : {self._cname}") 
        self.tea.output_details()

c1=Course()
c1.output_details()