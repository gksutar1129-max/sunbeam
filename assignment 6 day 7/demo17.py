#Given a list of numbers, use filter() to keep only multiples of 5.

def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"list :{numbers}")
    print(f"--"*20)
    num= lambda n: n%5==0
    num2=list( filter(num,numbers))
    print(f"multiples of 5 : {num2}")
fun()    

