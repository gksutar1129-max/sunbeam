def fun():
    s1=set()
    for i in range (20):
        i=int(input("enter the elements in set : "))
        s1.add(i)
    print(f"set of 1 to 20 numbers:{s1}")
    print(f"--"*20)
    even=set()
    for i in s1:
        if i %2==0:
            even.add(i)
    print(f"set of even numbers:{even}")
fun()            
