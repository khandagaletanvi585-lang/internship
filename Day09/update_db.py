import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Tanvi",
    database="iot_db"
)
v_id=input("enter id")
v_temp=float(input("enter temp.."))
query=f"update sensor_data set temperature = {v_temp} where id = {v_id};"
c1=connection.cursor()
c1.execute(query)
connection.commit()
print(f"data successfully added...")
c1.close()
connection.close()