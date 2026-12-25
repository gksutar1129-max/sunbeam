#Create a class Item with name and price.
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.
class Item:
    def __init__(self,name:str,price):
        self._name=name 
        self._price=price

class Cart :
    def __init__(self):
        self._item=[]
    def add_item(self,j):
        self._item.append(j)
    def output_details(self):
        for j in self._item:
           print(f"name :",j._name)  
           print("price :", j._price) 
           print(f"--"*20)
c1=Cart() 
n=int(input("enter the numbers of item : "))  
for i in range (n):
          name=input("enter the item: ")
          price=input("enter the price: ")
          print(f"--"*20)
          j= Item(name,price) 
          c1.add_item(j)

print(f"\nITEAM NAME AND PRICE DISPLAY :") 
c1.output_details()         



