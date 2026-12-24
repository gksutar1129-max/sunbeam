
#Create a class Temperature with a Celsius value.
#Add a method to convert it to Fahrenheit.
class temp:
    def __init__(self):
        self.celsius=int(input("enter the temp value : "))
        print(f"celsius value : {self.celsius}")
    def fahrenheit(self):
        self.fah_value=9/5*self.celsius+32
        print(f"fahrenheit temp : {self.fah_value}")   
f1=temp()
f1.fahrenheit()         