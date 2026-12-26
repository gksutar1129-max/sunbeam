import mysql.connector
connection =mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="abcd",
    database="student",

)
v_roll_no=int(input("enter the roll no :"))
v_email=input("enter the email : ")


q1= f"update students set email='{v_email}'where roll_no ={v_roll_no};"
c1=connection.cursor()
c1.execute(q1)
connection.commit()
print("data update ")
c1.close()
connection.close()