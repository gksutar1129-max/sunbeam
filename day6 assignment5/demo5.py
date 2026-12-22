def fun():
    fruit=set()
    a=int(input("enter the how many friuts in set : "))
    for i in range (a):
        ch=str(input("enter the fruits : "))
        fruit.add(ch)
    print(f"set_1={fruit}") 
    for i in range(3): 
        nem=str(input("enter the new friuts:"))
        fruit.add(nem)
    print(f"after adding new friuts ={fruit}")  
    for i in range(2):
        remove=str(input("enter removeable fruits :"))
        fruit.remove(remove)
    print(f"after removing new friuts ={fruit}")         
    
fun()    
