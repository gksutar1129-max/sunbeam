# Use filter() to extract numbers greater than 50 from a list.
def fun():
    list1=[55,12,78,90,56,34,22,11,79,100,25,35]
    print(f"list:{list}")
    print(f"--"*20)
    gr_50 = lambda n: n>=50
    gr_than_50 = list(filter(gr_50,list1))
    print(f"greater than 50 numbers from given list {gr_than_50}")
fun()    