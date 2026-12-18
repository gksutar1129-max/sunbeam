number=[]
n=int(input(f"enter how many number in list :"))
for i in range(n):
    num=int(input(f"enter the number:"))
    number.append(num)

    total =0
for num in number:
    if num %2==0:
        total=total+num
print(f"list := {number}")
print(f"sum of even number : ={total}")
