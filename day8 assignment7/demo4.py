#Create a class Circle with radius.
#Add a method to calculate the area.
class Circle :
    def __init__(self,radius:float):
        self.Radius =radius
    def print_details(self):
        print(f"radius : {self.Radius}")
   

    def calculator(self) :
        return 3.14*self.Radius*self.Radius
        
c1=Circle(2)
c1.print_details() 
print(f"area of circle : {c1.calculator()}")      


        
 