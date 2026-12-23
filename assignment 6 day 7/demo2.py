#Use map() to convert a list of integers into a list of strings.
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
def fun():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"--"*20)
    
    print(f"using map :")
    string_c =lambda n : str(n)
    string1=list(map(string_c,numbers))
    print(f"string converting: {string1},type={type(string1)}")
fun()    
