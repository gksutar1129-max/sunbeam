def fun():
    tuple=(11,22,12,13,45,67,78,90,13,14,16,32,45,67,80)
    print(f"tuple={tuple}")
    even=set()
    for i in tuple:
            if i %2==0:
                even.add(i)
    print(f"set of even numbers:{even}")
fun()           