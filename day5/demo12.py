def fun1():
    number=[]
    n=int(input("how many number in list:"))
    for i in range(n):
        num=int(input("enter the number :"))
        number.append(num)
    print("list:{list}")
    
    list10=[]
    for i in number:
        if i>=10:
           list10.append(i)
        
    print(f"list:{list10}")           
fun1()    