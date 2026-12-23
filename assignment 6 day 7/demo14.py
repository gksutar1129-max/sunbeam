#Given a list of strings, use filter() to keep only strings with length greater than 4.
def fun():
    name=["jay","ram","maithili","trupti","raj","eshita"]
    print(f"list1:{name}")
    print(f"--"*20)
    str1= lambda str: len(str)>4
    str_len=list(filter(str1,name))
    print(f"string length greater than 4 :{str_len}")
fun()    
