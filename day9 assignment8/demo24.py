import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="abcd",
    database="student"

)
q1=f"select * from students"
c1=connection.cursor()
c1.execute(q1)
students=c1.fetchall()
print(f"students data:")
for roll_no,name,email,course in students:
    print(f"roll_no={roll_no},name={name},email={email},course={course}")
c1.close()
connection.close()

