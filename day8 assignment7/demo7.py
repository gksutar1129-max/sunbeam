#Create a class BankAccount with:
#account number balance
#Add methods to deposit and withdraw money

class BankAccount :
    def __init__(self):
     self.acc_no=int(input("enter the account no : "))
     self.balance= int(input("enter the balance "))

    def print_details (self):
       print(f"self acc_no : {self.acc_no}")
       print(f"balance : { self.balance}")

    def deposit(self ):
       self.amount=int(input("enter the  deposit amount : "))
       print (f" amount : {self.amount}")
       self.total_balance= self.balance + self.amount
       print(f"amount deposit done.... ")
       print(f" total balance : {self.total_balance}")

    def withdrow(self):
       self.withdrow_amount= int(input("enter the withdrow amount : "))
       print(f"withdrow amount : {self.withdrow_amount}") 

       if self.total_balance >= self.withdrow_amount:
          self.w1=self.total_balance-self.withdrow_amount
          print(f"total balance after withdrow : {self.w1}")
       else :  
           print(f"insufficient balance... ")
b1=BankAccount()
b1. print_details()
b1.deposit()
b1.withdrow()
     