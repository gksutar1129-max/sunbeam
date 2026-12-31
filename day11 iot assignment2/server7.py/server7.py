#Create a Flask-based Smart Home Monitoring System:
# Accept sensor data (light status, fan status, temperature) via /update.
#Store values in a database.
#Provide a /status route that shows:
#ON/OFF status of devices
#Current temperatureSUNBEAM


from flask import Flask, request, jsonify
from database import execute_select_query, execute_query

srv = Flask(__name__)


@srv.get('/')
def homepage():
    return "Home Monitoring System...."


# INSERT, SELECT, UPDATE, DELETE
@srv.route('/sensordata', methods=['GET', 'PUT', 'POST', 'DELETE'])
def sensor_reading():

    if request.method == 'GET':
        query = "select * from sensor_data;"
        readings = execute_select_query(query)
        extra_msg = f"{readings}"

    elif request.method == 'POST':
        data = request.get_json()

        id = data.get('id')
        light = data.get('light')
        fan = data.get('fan')
        temp = data.get('temp')

        query = f"""insert into sensor_data
        (id, light, fan, temp)
        values ({id}, {int(light)}, {int(fan)}, {temp})"""

        execute_query(query)
        extra_msg = "Readings added into table !!!"

    elif request.method == 'PUT':
        data = request.get_json()

        id = data.get('id')
        temp = data.get('temp')

        query = f"update sensor_data set temp={temp} where id={id};"
        execute_query(query)

        extra_msg = f"Updated data with id {id}"

    elif request.method == 'DELETE':
        data = request.get_json()
        id = data.get('id')

        query = f"delete from sensor_data where id={id};"
        execute_query(query)

        extra_msg = f"Deleted data with id {id}"

    custom_response = {
        "Response Code": 200,
        "Response msg": "OK",
        "extra msg": extra_msg
    }

    return jsonify(custom_response)


# Smart Home Current Status
@srv.route('/status', methods=['GET'])
def sensor_status():

    query = """
    select light, fan, temp
    from sensor_data
    order by id desc limit 1;
    """

    status = execute_select_query(query)

    if not status:
        return jsonify({"message": "No sensor data available"})

    light_val = status[0][0]
    fan_val = status[0][1]
    temp = status[0][2]

    if light_val == True or light_val == 1:
        light_status = "ON"
    else:
        light_status = "OFF"

    if fan_val == True or fan_val == 1:
        fan_status = "ON"
    else:
        fan_status = "OFF"

    extra_msg = (
        f"Light Status: {light_status} | "
        f"Fan Status: {fan_status} | "
        f"Temperature: {temp} °C"
    )

    custom_response = {
        "Response Code": 200,
        "Response msg": "OK",
        "extra msg": extra_msg
    }

    return jsonify(custom_response)


if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)
