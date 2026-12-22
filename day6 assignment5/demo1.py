def fun():
    student={
       "name": "gayatri",
        "age":21,
        "roll_no":22,
        "mark": 95   }
    for i in student:
        print(f"{i}:{student[i]}")
    student['mark']=85
    print(f"student  after updating mark:{student}")    
    student['grade']='A'
    print(f"student after adding grade :{student}")
fun()        