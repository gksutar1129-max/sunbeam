def fun():
   found=False
   number=[]
   n=int(input("how many number in list :"))
   for i in range(n):
    num1=int(input("enter the number:"))
    number.append(num1)
   print(f"list:={number}")

   a=int(input("enter the search number : "))
   
   for num1 in number:
      if num1==a:
        found=True
        break
   if found :
        print(f"enter number {a} is exist...")
   else :
        print(f"enter number{a} is not exist...")
fun()      