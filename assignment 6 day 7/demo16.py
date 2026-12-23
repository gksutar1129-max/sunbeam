#Use filter() to remove empty strings from a list.
def fun():
    name=["jay","","maithili","trupti","","eshita","","ram"]
    print(f"list1:{name}")
    print(f"--"*20)
    str1_r= lambda n:len(n)>0
    str_empty=list(filter(str1_r,name))
    print(f"remove empty string  :{str_empty}")
fun()    
