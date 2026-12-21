number=[]
n=int(input("how many number:"))
def fun1():
    for i in range(n):
       num1=int(input("enter the number:"))
       number.append(num1)
    print(f"list : {number}")
    list2=[]
    for i in number :
        if i %2==0:
            list2.append(i)
    print(f"list2 : {list2}")        
      
    
fun1()
    