#Create a class Counter with a value starting at 0.
#Add methods to: increment , decrement ,display value
class Counter :
    def __init__(self):
       pass  
    def increment (self):
        
        self.num1=int(input("enter the range of increment num : "))
        for self.i in range (self.num1) :
            self.i +=1
            print(f"increment : {self.i}")
    def decrement (self) :
        self.dec=int(input("enter the range of  dectrement num :")) 
        for self.d in range (self.dec) :
            self.i-=1
            print(f"decrement : {self.i}")   
c1=Counter()
c1 .increment() 
c1.decrement()          
