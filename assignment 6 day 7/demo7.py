#Use map() to convert a list of strings to uppercase.
def fun():
    list1=["tanvi","gayatri","trupti","eshita","maithili"]
    print(f"list:{list1}")
    
    str_upper=lambda str: str.upper()
    str_upper1=list(map(str_upper,list1))
    print(f"list of string to uppercase:{str_upper1}")
fun()    