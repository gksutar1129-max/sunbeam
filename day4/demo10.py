num=int(input(" enter the num : "))
def positive(num):
    if num==0:
       return print(f"number is zero.")
    elif num>0:
        return print(f"number is positive.")

    else:
         return print(f"number is negative.")
positive(num)        