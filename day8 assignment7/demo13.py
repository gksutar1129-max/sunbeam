#Create a class Address with city and state.
#Create a class Person that has an Address object.
#Display person and address details

class Address:
    def __init__(self,city:str,state:str):
        self._city=city
        self._state=state
    def print_details(self):
        print(f"city :{self._city},state:{self._state}")

class person:
    def __init__(self,name:str,a1:Address):
        self._name=name
        self._address=a1

    def print_details(self):
        print(f"name : {self._name}")    
        self._address.print_details()

a1=Address("ichalkaranji","kolhapur")  
 
p1=person("gayatri",a1)     
p1.print_details()