
import mysql.connector
connection = mysql.connector.connect(
    host = "localhost" ,
    port = 3306,
    user = "root",
    password = "abcd",
    database = "student"
)
roll_no = int(input("Enter the roll no :"))
name = input("Enter the name :")
email = input("Enter the email :")
course = input("Enter the course :")
query = f"INSERT INTO students VALUES({roll_no},'{name}','{email}','{course}');"
c1 = connection.cursor()
c1.execute(query)
connection.commit()

print(f"Data written")

# close the cursor
c1.close()

# close the connection with mysql server
c1.close()