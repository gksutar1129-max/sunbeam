def fun():
    number=[]
    n=int(input("Enter the how many number in list : "))
    for i in range(n):
        num1=int(input("enter the number in list :"))
        number.append(num1)
    print(f"list: ={number}") 
    a=int(input("enter the number : ")) 
    
    count=0 
    for num1 in number:
        if a==num1:
          count +=1
    print(f"frequncy of {a} is:{count}" ) 

fun()
