def fun1():
    number=[12,6,89,76,10]
    print(f"list:={number}")
    small=number[0]
    for i in number:
      if i <small:
       small=i
    print(f"smallest elements in list ={small}") 
    
fun1()

