def fun():
    n1=[12,13,14,15,16,17,18,19,20]
    
    print(f"using map :")
    string_c =lambda n : str(n)
    string1=list(map(string_c,n1))
    print(f"string converting: {string1},type={type(string1)}")
fun()    
