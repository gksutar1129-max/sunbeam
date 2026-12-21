def fun():
    list=[]
    n=int(input("how many number in list :"))
    for i in range(n):
        num=int(input("enter the elements :"))
        list.append(num)
    print(f"list : {list}") 
    
    list.sort()
    list.reverse()  
    print(f"sorted elements : {list}")
    print(f"second largest number in list ={list[1]}")
fun()    