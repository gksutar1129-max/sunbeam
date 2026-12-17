year=int(input("enter the year : "))
def leap_year(year):
    
    if (year%4==0 and year%100 !=0):
       return print(f" {year} = year is leap ")
    else:
      return print(f" {year} = year is not leap")  
leap_year(year)    