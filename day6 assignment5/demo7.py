def fun():
    number={1,2,3,4,5,6,7,8,9,10}
    print(f"set of 1 to 10 numbers:{number}")
    print(f"--"*20)
    square=set()
    for i in number:
            square.add(i**2)
    print(f"square of 1 to 10 numbers: {square}")    
fun()        

