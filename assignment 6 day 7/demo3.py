#Use map() to multiply each element of a list by 10.
#numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
def fun():
  numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
  print(f"list={numbers}") 
  print(f"--"*20)  

  mul_10 = lambda n : n*10
  num1=list(map(mul_10,numbers))
  print(f"after multiply by 10 : {num1}")
fun()  