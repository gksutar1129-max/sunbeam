sub1=int(input(" MARK OF 1ST SUB :"))
sub2=int(input(" MARK OF 2ST SUB :"))
sub3=int(input("MARK OF 3ST SUB :"))
avg = (sub1+sub2+sub3)/3
print(f"average = {avg}")
def average(sub1,sub2,sub3):
   if avg>=90 :
    print(f"Grade = A")
   elif avg>=75:
    print(f"Grade = B")
   elif avg>=50:
    print(f"Grade = C") 
   else:
    print(f"Grade = F")       
average(sub1,sub2,sub3)