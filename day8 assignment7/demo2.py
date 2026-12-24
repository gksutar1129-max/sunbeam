#Create a class Car with attributes: brand and model.
#Add a method to display car details.
class car :
    def __init__(self,brand:str,model:str):
        self.Brand=brand
        self.Model=model
    def print_details(self): 
        print(f"BRAND : {self.Brand}")   
        print(f"MODEL:{self.Model}")
c1=car("mahindra","thar")
c2=car("tata"," inova")  
c1.print_details()
c2.print_details()      