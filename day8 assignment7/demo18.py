#Create a class Employee with name and salary.
#Create a class Company that stores multiple employees.
#Add a method to display all employee details.
class Employee:
    def __init__(self,name,salary):
        self._name=name 
        self._salary=salary

    def print_details(self):
         print(f"name : {self._name}")
         print(f"salary :{self._salary}")

class Company :
    def __init__(self,company_name):
       self._Cname=company_name
        
       self.emp=[]

       i1=Employee("Gayatri",600000)
       self.emp.append(i1)
        

       i2=Employee("Shraddha",600000)
       self.emp.append(i2)
       

       i3=Employee("tanvi",600000)
       self.emp.append(i3)
        
            
    def output_details(self):
        for i in self.emp:
            print(f"company name  : {self._Cname}")
            i.print_details()
            print(f"--"*20)          
c1=Company("tata")
c1.output_details()  




