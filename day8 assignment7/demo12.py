#Create a class Author with name.
#Create a class Book that has an Author object.
#Display book and author details.
class Author :
    def __init__(self,name:str):
       self._name=name
    
    def print_details(self): 
        print(f"name of author :{self._name}") 

class Book:
    def __init__ (self,book_name:str,a1:Author):
        self._book_name=book_name
        self._author=a1
        
    def print_details(self) :
        print(f"name of book : {self._book_name}") 
        self._author.print_details()
a1=Author("gayatri")        
b1=Book("gs",a1)
b1.print_details()         