import mysql.connector 
def get_connection() :
    connection=mysql.connector.connect(
        user = "root",
        password="abcd",
        database="home_Monitoring_System",
        host="localhost",
        port=3306    
    )

    return connection
def execute_select_query(query):
    
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(query)
        data=cursor.fetchall()
        cursor.close()
        connection.close()
        return data

def execute_query(query):
      connection=get_connection()
      c1=connection.cursor()
      c1.execute(query)
      connection.commit()
      c1.close()
      connection.close()    