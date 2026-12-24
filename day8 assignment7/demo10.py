#Create a class Book with title and author.
#Add a method to display book details.
class Book :
    def __init__(self):
        pass
    def input_details(self):

        self.name=str(input("enter the book title : "))
       
        self.author=str(input("enter the author name:"))
        
    def output_details(self):
        print(f"Book_title : {self.name}")
        print(f"Author  : {self.author}")

b1=Book()
b1.input_details()
b1.output_details()


