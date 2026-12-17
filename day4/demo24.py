num1=int(input("enter the num1 : "))
num2=int(input("enter the num2 : "))
print(f"num1= {num1},num2= {num2}")
op=input("enter the operator(+,-,*,/) :")
def calculator_op(num1,num2):
    if (op== '+'):
       return print(f"sum := {num1+num2}")
    elif (op== '-'):
           return print(f"sub := {num1-num2}")
    elif (op== '*'):
           return print(f"mul: ={num1*num2}")
    elif(op=='/'):
         return print(f"div: ={num1/num2}")
    else :
         return(print(f"invalid choice"))
calculator_op(num1,num2)
         