#Create a class Item with name and price.
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.
class Item:
    def __init__(self,name:str,price:int):
        self.name=name 
        self.price=price

    def print_details(self):
         print(f"name : {self.name}")
         print(f"price :{self.price}")

class Cart :
    def __init__(self):
        self.item=[]

        i1=Item("book",100)
        self.item.append(i1)
        

        i2=Item("pen",10)
        self.item.append(i2)
       

        i3=Item("notebook",20)
        self.item.append(i3)
        
            
    def output_details(self):
        for i in self.item:
            i.print_details()
            print(f"--"*20)
    def total(self):
        total=0
        for i in self.item:
          total+=i.price
        return total        
           
c1=Cart() 
print(f"\nITEAM NAME AND PRICE DISPLAY :") 
c1.output_details()  
print(f"total bill : {c1.total()}")



