#Create a class Engine with attribute power.
#Create a class Car that has an Engine object.
#Display car and engine details
class engine :
    def input_details(self):    
        self.power = int(input ("enter the power : "))

    def output_details(self):
        print (f"power : {self.power}")

class car : 
    def __init__(self):
        self.model=str(input("enter the model : "))
        self.company =str (input("enter the company :"))
        self.engine=engine()
        self.engine.input_details()
        
   
    def output_details(self):
        print(f"model : {self.model}") 
        print(f"company : {self.company}")
       
        self.engine.output_details() 

c1=car()
c1.output_details()
