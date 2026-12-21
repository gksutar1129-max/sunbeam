def fun():
    list=[]
    n=int(input("how many element in list :"))
    for i in range(n):
       num=int(input("enter the elements : ")) 
       list.append(num)
    print(f"list={list}") 
    a=int(input("removable element:")) 
    
    list.remove(a)
    print(f"remove the element {list}")

    list. clear()
    print(f" clear list :{list}")
    
   
fun()      