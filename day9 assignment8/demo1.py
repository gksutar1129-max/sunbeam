#Given a list of integers, use map() to create a new list containing the square of each number.
def fun():
    numbers =[]
    n=int(input("enter how many numbers in list :"))
    for i in range (n):
        num=int(input("enter the number : "))
        
        numbers.append(num)
    print(f"--"*20) 
    squ=lambda n: n**2
    squ_val=list(map(squ,numbers))
    print(f"list:{numbers}")
    print(f"squ_val:{squ_val}")
fun()    