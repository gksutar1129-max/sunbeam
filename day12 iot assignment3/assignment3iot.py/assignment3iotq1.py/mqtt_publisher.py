#Create a MQTT-based Smart Home Monitoring System:
#publish sensor data (intensity, temperature) on topics (sensor/ldr, sensor/lm35).
#subscribe for sensor data and add it in a database.

import paho.mqtt.client as mqtt
import time

client = mqtt.Client()
client.connect("localhost",1883)
while True:
    intensity=input("enter LDR intensity :")
    temp=input("enter temperature :")
    client.publish("sensor/ldr",intensity)
    client.publish("sensor/lm35",temp)
    
  
    
    print("LDR:",intensity)
    print("temperature:",temp)
    
    time .sleep(1)
    
