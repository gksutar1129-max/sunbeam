#Use map() to calculate the cube of each number in a list
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"list:{numbers}")
    c1=lambda n:n**3
    cube=list(map(c1,numbers))
    print(f"cube of each numbers : {cube}")
fun()    