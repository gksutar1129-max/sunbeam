#Create a class Battery with capacity.
#Create a class Mobile that contains a Battery object.
#Display mobile and battery details.
class Battery:
    def __init__(self,capacity:int):
        self._capacity=capacity

    def print_details(self):
        print(f"capacity :{self._capacity}") 
        
class Moblie :
    def __init__(self,model:str,b1:Battery):
        self._model=model
        self._battery=b1           

    def print_details(self):
        print(f"model :{self._model}")
        self._battery.print_details()

b1=Battery(50) 
m1=Moblie("vivo",b1)  
m1.print_details()     