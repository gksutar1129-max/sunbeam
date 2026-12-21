def fun():
    list=[]
    n=int(input("how many element in list :"))
    for i in range(n):
       num=int(input("enter the elements : ")) 
       list.append(num)
    print(f"list={list}")   
    rev_list=[]
    for i in list:
        rev_list.insert(0,i)
    print(f"rev list is : {rev_list}")    
fun()    
