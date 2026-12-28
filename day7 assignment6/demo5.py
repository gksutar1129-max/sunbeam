#Use map() to find the length of each string in a list of names.

def fun():
    list1=["gayatri","tanvi","trupti","maithili"]
    print(f"list:{list}")
    print(f"--"*20)
    print(f"using the map:")
    str_1=lambda str: len(str)
    str_len=list(map(str_1,list1))
    print(f"length of string : {str_len}")
fun()    