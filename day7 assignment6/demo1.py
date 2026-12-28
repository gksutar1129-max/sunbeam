#list to be used in the question
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Use map() to create a new list containing the square of each number from a given list.
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"--"*20) 
    squ=lambda n: n**2
    squ_val=list(map(squ,numbers))
    print(f"list:{numbers}")
    print(f"squ_val:{squ_val}")
fun()    