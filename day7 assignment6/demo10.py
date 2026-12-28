#Given a list of prices, use map() to apply a 10% discount
def fun():
    price = [100,200,300,400,500,600,700,800,900]
    print(f"list:{price}")
    print(f"--"*20)
    c1=lambda n:n*0.1
    num1=list(map(c1,price))
    print(f"10% discount to each price : {num1}")
fun()    