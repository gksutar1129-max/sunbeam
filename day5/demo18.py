def fun():
    list1=[]
    n=int(input("how many elements in list 1 : "))
    for i in range (n):
        num=int(input("enter the elements in list 1 :" ))
        list1.append(num)
    print(f"list 1 = {list1}") 

    list2=[]
    for i in list1 :
        if i not in list2:
            list2.append(i)
    print(f"list after removing duplication : {list2}")  
fun()          