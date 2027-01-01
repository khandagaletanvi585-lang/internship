import paho.mqtt.client as mqtt
import time

client = mqtt.Client()
client.connect("localhost",1883)
while True:
    intensity=float(input("enter the Intensity : "))
    temperature=float(input("enter the Temperature : "))
    client.publish("sensor/idr",intensity)
    client.publish("sensor/lm35",temperature)
    print("Intensity : ",intensity)
    print("temperature : ", temperature)
    time .sleep(5)