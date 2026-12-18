def fun():
    number=[1,2,35,67,-1,-3,-5,-7,46,78]
    print(f"list:{number}")
    pos=0
    neg=0
    for num in number:
        if num>0:
            pos+=1
        else:num<=0
        neg+=1
    print (f"count of pos number : {pos}")
    print (f"count of pos number : {neg}")           
fun()