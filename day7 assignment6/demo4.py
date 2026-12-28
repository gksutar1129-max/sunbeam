#Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.
#Formula: F = (C × 9/5) + 32
def fun():
    celsius = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
    print(f"list:{celsius}")
    print(f"--"*20) 
    num=lambda n: (n*9/5)+32
    fahrenheit=list(map(num,celsius))
    print(f"fahrenheit:{fahrenheit}")
fun()    
