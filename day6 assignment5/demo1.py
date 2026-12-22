def fun():
    student={
       "name": "gayatri",
        "age":21,
        "roll_no":22,
        "mark": 95   }
    
    for i in student:
        print(f"{i}:{student[i]}")
    print(f"--"*50)    
    student['mark']=92
    print(f"student  after updating mark:{student}") 
    print(f"--"*50)    
    student['grade']='A'
    print(f"student after adding grade :{student}")
fun()        