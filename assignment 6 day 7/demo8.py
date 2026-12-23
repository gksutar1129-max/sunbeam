#Use map() to add 5 to every element in a list
def fun():
  numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
  print(f"list:{numbers}")
  print(f"--"*20)
  add_5=lambda n: n+5
  add_5_every=list(map(add_5,numbers))
  print(f"add 5 to every elements in list: {add_5_every}")
fun()  