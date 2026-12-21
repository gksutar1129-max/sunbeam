def fun():
    list=[]
    n=int(input("how many element in list :"))
    for i in range(n):
       num=int(input("enter the elements in list 1 : ")) 
       list.append(num)
    print(f"list1={list}")   
    list2=[]
    for i in range(n):
        num1=int(input("enter the element in  list 2 : "))
        list2.append(num1)
    print(f"list2 : {list2}") 
    common=[]
    for i in list:
        if i in list2:
            common.append(i)
    print(f" comman elements in both list : {common}")        
            
fun()   