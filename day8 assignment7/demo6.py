#Create a class Calculator with methods:
#add(a, b)
#subtract(a, b)
#multiply(a, b)
#divide(a, b)
class Calculator :
    def __init__(self):
        self.num1=int(input("enter the num1 :"))
        self.num2=int(input("enter the nim2 :"))

    def print_details(self):
        print(f"num1 : {self.num1}")
        print(f"num2 : {self.num2}")
    
    def add(self):
        return self.num1 +self.num2 
    def sub(self):
        return self.num1-self.num2
    def mul(self):
        print(f"mul :{self.num1*self.num2}")   
    def div(self):
        print(f"div :{self.num1/self.num2}") 
    
             
a1=Calculator()
a1.print_details() 
print(f"calculation of numbers : ") 
print(f"add :  {a1.add()}")
print(f"sub : {a1.sub()}")  
a1.div()
a1.mul()   
    
       
        