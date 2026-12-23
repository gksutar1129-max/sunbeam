#Use filter() to extract positive numbers from a list.
def fun():
    numbers = [-1, -2, -3, 4, 5, -6, 7, 8, -9, 10,-11,12,-14,18]
    print(f"list:{numbers}")
    print(f"--"*20)
    pos_num=lambda n : n>0
    positive=list(filter(pos_num,numbers))
    print(f"even numbers from exixting list :{positive}")
fun()    