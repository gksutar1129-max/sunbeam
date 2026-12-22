def fun():
    s1={1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20}
    print(f"set of 1 to 20 numbers:{s1}")
    print(f"--"*20)
    even=set()
    for i in s1:
        if i %2==0:
            even.add(i)
    print(f"set of even numbers:{even}")
fun()            
