#Create a Flask-based Smart Home Monitoring System:
# Accept sensor data (light status, fan status, temperature) via /update.
#Store values in a database.
#Provide a /status route that shows:
#ON/OFF status of devices
#Current temperatureSUNBEAM

from flask import Flask,request, jsonify
from database import execute_select_query,execute_query
srv=Flask('__name__')

@srv.get('/')
def homepage():
    return f"Home Monitoring System...."


@srv .route('/sensordata',methods=['GET','PUT','POST','DELETE'])
def sensor_reading():
    if request.method=='GET':
        query="select *from sensor_data;"
        readings=execute_select_query(query)
        extra_msg =f"{readings}"

    elif request.method=='POST' :
        id = request.get_json().get('id')
        light=request.get_json().get('light')
        fan=request.get_json().get('fan')
        temp=request.get_json().get('temp')
        query=F"insert into sensor_data ( id ,light,fan,temp)values ('{id}','{light}','{fan}','{temp}')"
        execute_query(query)
        extra_msg = "Readings is added into table !!!"


    elif request.method=='PUT'   :
        id = request.get_json().get('id')
        temp=request.get_json().get('temp') 
        query=f"update sensor_data set temp={temp}where id={id};"
        execute_query(query)
        extra_msg= f" updated data with id {id}"

    elif request.method =='DELETE':
        id=request.get__json().get('id')
        query=f"delete from sensor_data where id ={id};"
        execute_query(query)
        extra_msg= f" delete data with id{id}"



    
    custom_response = {
           "Response Code": 200,
           "Response msg": "OK",
           "extra msg": extra_msg
       }
    return jsonify(custom_response)


@srv.route('/data', methods=['GET']) 
def sensor_status ():
         query = f"select light,fan,temp from sensor_data order by id desc limit 1;"
         status = execute_select_query(query) 

         light_val=status[0][0]
         fan_val=status[0][1]
         temp=status[0][2]
         if light_val==True or light_val==1:
            light_status="on"
         elif light_val==False or light_status==0: 
            light_status="off"  

         if fan_val==True or fan_val==1:
                      light_status="on"
         elif fan_val==False or fan_val==0: 
                      light_status="off"      
                                 
         extra_msg= f"light status :{light_status}|fan status :{fan_val}|temp:{temp} !!!"

         custom_response = {
                   "Response Code": 200,
                   "Response msg": "OK",
                   "extra msg": extra_msg
               } 
         return jsonify(custom_response)


if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)


