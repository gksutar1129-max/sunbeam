number=[]
n=int(input("how many number:"))
def fun1():
    for i in range(n):
       num1=int(input("enter the number:"))
       number.append(num1)
       count=0
    for num1 in number:
        if num1 % 2==0:
            count=count+1
    print(f"list: {number}")
             
    print(f"number of count ={count}")
fun1()
    