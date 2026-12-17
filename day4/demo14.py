s1=int(input("enter the 1st side :"))
s2=int(input("enter the 2st side :"))
s3=int(input("enter the 3st side :"))
def triangle(s1,s2,s3):
    if s1+s2>s3 and s1+s3>s2 and s2+s3>s1:
        return print(f"triangle is valid")
    else:
        return print(f"tringle is invalid")
triangle(s1,s2,s3)    
