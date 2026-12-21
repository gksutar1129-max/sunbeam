def fun1():
    number=[12,67,89,76,10]
    print(f"list:={number}")
    large=number[0]
    for i in number:
      if i >large:
       large=i
    print(f"large elements in list ={large}") 
    
fun1()


    
        