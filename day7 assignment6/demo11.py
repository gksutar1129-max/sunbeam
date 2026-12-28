#Use filter() to create a list of even numbers from a given
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"list:{list}")
    print(f"--"*20)
    even_num=lambda n : n%2==0
    even=list(filter(even_num,numbers))
    print(f"even numbers from exixting list :{even}")
fun()    
