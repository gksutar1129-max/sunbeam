
def calculate_salary():
    salary=int(input("enter the salary : "))
    HRA=salary*20/100
    DA=salary*10/100
    gross_salary= salary + HRA + DA
 
    if gross_salary >=50000:
        bouns=gross_salary*0.05
    else:
      bouns=gross_salary*0.02

    final_salary= bouns + gross_salary   

    print(f"salary={salary}, gross_salary={gross_salary}, bouns={bouns}, final_salary={final_salary}")    
calculate_salary()    

