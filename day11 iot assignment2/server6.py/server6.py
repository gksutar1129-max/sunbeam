#Q2
#Create a python flask server to perform CRUD operation on table which is created earlier.
#table has following fields:
#Sensor ID
#Moisture level
#Date and Time
#Retrieve and display all records where moisture level is below a threshold value

from flask import Flask ,request
from database import execute_query,execute_select_query

srv=Flask(__name__)
@srv.get('/')
def homepage():
    return " AGRICULTURE MANAGEMENT...."

@srv.post('/adddata')
def add_data():
    id= request. form. get('id')
    moiture_level=request.form.get('moiture_level')
    query=f"insert into soil_moiture(sensor_id,moiture_level) values('{id}','{moiture_level}');"
    execute_query(query)
    return f"New record with id {id} added successfully....!!"


@srv.get('/getdata')
def get_data():
    query="select *from soil_moiture ;"
    a=execute_select_query(query)
    return f" list of sensor data : {a}"


@srv.put('/changeddata')
def change_data():
    sensor_id=request.form.get('sensor_id')
    moiture_level=request.form.get('moiture_level')
    query=f"update soil_moiture set moiture_level='{moiture_level}' where sensor_id='{sensor_id}';"
    
    execute_query(query)
    return f"updated data with id {sensor_id} is updated...!! : "



@srv.delete('/deletedata')
def delete_data():
    sensor_id=request.form.get('sensor_id')
    query=f"delete from soil_moiture where sensor_id = '{sensor_id}';"
    execute_query(query)
    return f" data with id {sensor_id} deleted successfully"



@srv.get('/thresholddata')
def check_threshold():
    moiture_level=request.form.get('moiture_level')
    query= f"select *from soil_moiture where moiture_level <{moiture_level};" 
    data= execute_select_query(query)
    print(f"record below threshold level: ")
    for i in data:
       print(i)
    return f" threshold values : "            

if __name__ =='__main__':
   srv.run(host="127.0.0.1",port=4000,debug=True)
    




