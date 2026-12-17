name1=str(input("enter the name :"))
mark1=float(input("enter the mark :"))
def student_result(name,mark):
    print(f"name={name},mark={mark}")
    if mark>=40:
        print(f"passing")
    else:
        print(f"fail")

student_result(name1,mark1)


    
         
