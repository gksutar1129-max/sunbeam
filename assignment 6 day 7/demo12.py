#Use filter() to create a list of odd numbers from a given list.
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"list:{numbers}")
    print(f"--"*20)
    odd_num=lambda n : n%2==1
    odd=list(filter(odd_num,numbers))
    print(f"even numbers from exixting list :{odd}")
fun()    
