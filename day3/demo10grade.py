sub1=int(input(" MARK OF 1ST SUB :"))
sub2=int(input(" MARK OF 2ST SUB :"))
sub3=int(input("MARK OF 3ST SUB :"))
avg= (sub1+sub2+sub3)/3
print(f"average: {avg}")
if avg>=90 and avg<=100:
    print(f"Grade = A")
elif avg>=80:
    print(f"Grade = B")
elif avg>=70:
    print(f"Grade = C")
elif avg>=60:
    print(f"Grade = D")   
else:
     print(f"Grade = fail")       


