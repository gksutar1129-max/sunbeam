#Create a class Person with attributes: name and age.
#Create an object and print its details.

class person:
    def __init__(self,Name:str,Age:int) :
        self.NAME=Name
        self.AGE=Age

    def print_details(self):
        print(f"Name: {self.NAME}") 
        print(f"Age : {self.AGE}")  

P1=person("AAA",23) 
P2=person("trupti",21)
P1.print_details()
P2.print_details()
        