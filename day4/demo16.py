


n=int(input("enter the number :"))
def fact(n):
    i=1
    fact=1
    while i<=n:
        fact= i*fact
        i=i+1
    print(f"fact = {fact}")
fact(n)      