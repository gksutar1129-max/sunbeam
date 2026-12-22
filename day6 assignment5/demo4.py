def stu_fun():
    monday=set()
    n1=int(input("enter number of monday student : "))
    print(f"enter the student in set : ")
    for i in range(n1):
        name=input("enter student name :")
        monday.add(name)
    print(f"student: {monday}") 
    
    print(f"students who attended only monday:{monday}") 
    #print(f"students: {monday}")
    print(f"--"*20)

    tuesday=set()
    n=int(input("enter no of  tuesday student  : "))

    print(f"enter the student in set : ")
    for i in range(n):
      i=str(input("enter the student name : "))
      tuesday.add(i)
    print(f"student: {tuesday}") 

    print(f"students who attended only tuesday{tuesday}") 
    print(f"students: {tuesday}")
    print(f"--"*20)
    both_day= monday & tuesday
    print(f"student who attended both day :{both_day}")
    

stu_fun()      
