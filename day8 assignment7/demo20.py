#Create a class Product with name and price.
#Create a class Order that contains multiple products.
#Add a method to calculate the total order amount
class Product :
    def __init__(self,name ,price ):
        self .name=name
        self. price=price
class Order :
    def __init__(self):
        self._product=[] 

    def add_product(self,s) :  
        self._product.append(s)  

    def total(self):
        total=0
        for s in self._product:
           total=total+ s.price 
        print(f"total bill : {total}")  

    def output_details(self):
         for s in self._product:
             print("product_name:",s.name, "product_price :", s.price) 
o1=Order()
n=int(input("enter the number of product : ")) 
for i in range(n):
    name=input("enter the product : ")
    price=int (input("enter the price : "))   
    print(f"--"*20)
    s=Product(name,price)
    o1.add_product(s)
o1.output_details() 
print(f"--"*20) 
o1.total()  