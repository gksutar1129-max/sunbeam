num1=int(input("enter the number :"))
num2=int(input("enter the number :"))
num3=int(input("enter the number :"))
print(f"num1={num1}, num2={num2}, num3={num3}")
def maximum(num1,num2,num3):
    if num1>num2 and num1>num3:
        return num1 
       
       
    elif num2>num1 and num2>num3:
        return num2
       
    else:
        return num3

max_no=maximum(num1,num2,num3)
print(f" max no is ={max_no}")
    
    

     