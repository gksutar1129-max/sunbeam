def fun():
    list1=[]
    n=int(input("how many elements in list 1 : "))
    for i in range (n):
        num=int(input("enter the elements in list 1 :" ))
        list1.append(num)
    print(f"list 1 = {list1}") 

    list2=[]
    n=int(input("how many elements in list 2 : "))
    for i in range (n):
            num=int(input("enter the elements in list 2 :" ))
            list2.append(num)
    print(f"list 2 = {list2}") 

    list3=[]
    
    for i in list1:
        list3.append(i)
    for i in list2:
              
        list3.append(i)
    
    print(f" merge list : {list3}")  
fun()        

