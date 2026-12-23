#From a list of numbers, use filter() to select even numbers, then use map() to square them.
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"list:{numbers}")
    print(f"--"*20)
    even_num=lambda n : n%2==0
    even=list(filter(even_num,numbers))
    print(f"even numbers from exixting list :{even}")
    sq=lambda n: n**2
    square=list(map(sq,even))
    print(f"square of even number using filter and map : {square}")
fun()    
