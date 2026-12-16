def max(a,b,c):
    if a>=b and a>=c:
      return a  
    elif b>=a and b>=c:
       return b
    else:
       return c



a=int(input("enter 1st number : "))
b=int(input("enter 1st number : "))
c=int(input("enter 1st number : "))
result=max(a,b,c)
print(f"maximum number is : {result}")