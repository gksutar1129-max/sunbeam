def fun():
    list=[]
    n=int(input("how many elements in list :"))
    for i in range(n):
        num=int(input("enter the elements : "))
        list.append(num)
    print(f"list : {list}") 
    
    list.sort()
    print(f"sorted list : {list}")  
fun()     