import mysql.connector

connection = mysql.connector.connect(
    host = "localhost",
    port = 3306,
    user = "root",
    password = "abcd",
    database = "iot_db"
)
id = int(input("Enter the id :"))
temprature = input("Enter the temp :")
humidity = input("Enter the humidity :")
gas_value = input("Enter the gas value :")


query = f"INSERT INTO sensor_data VALUES({id},{id},'{temprature}','{temprature}',{humidity},{humidity},{gas_value},{gas_value});"

c1=connection.cursor()
c1.execute(query)
c1.close()
c1.close()