#Create a python flask server to perform CRUD operation on table sensor_readingstable sensor_readings has fields:
#id,temperature,humidity ,timestamp also add web service to display all records where value is below a threshold value
from flask import Flask ,request
from database import execute_query,execute_select_query
srv=Flask(__name__)
@srv. get('/')
def homepage():
    return  "SENSOR READING....!!"


@srv.post('/adddata')
def adddata():
    id= request.form. get('id')
    temp=request.form.get('temp')
    humidity=request.form.get('humidity')
    query=f"insert into sensor_reading (id,temp,humidity ) values ('{id}','{temp}','{humidity}');"
    execute_query(query)
    return f"data with id {id} added successfully ....!!"


@srv.get('/readdata')
def readdata():
    query=f"select *from sensor_reading;"
    a=execute_select_query(query)
    return f"sensor reading : {a}"

@srv.put('/updatedata')
def updatedata():
    id=request.form.get('id')
    temp=request.form.get('temp')
    humidity=request.form.get('humidity')
    query=f"update sensor_reading set temp = '{temp}',humidity='{humidity}'where id = '{id}';"
    execute_query(query)
    return f" update sensor reading with id {id} successfully ...!!"


@srv .delete('/deletedata')
def deletedata():
    id=request.form.get('id')
    query=f"delete from sensor_reading where id= '{id}'"
    b=execute_query(query)
    return f"sensor reading delete with id {id} successfully ....!!"


@srv .get('/threshold')
def thresholddata():
    temp=request.form.get('temp')
    query=f"select *from sensor_reading where temp <'{temp}';"
    data=execute_select_query(query)
    return f" sensor reading below threshold level '{data}'"



if __name__=='__main__':
   srv.run(host="0.0.0.0",port=4000,debug="true")