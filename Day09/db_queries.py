import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Tanvi",
    database="iot_db"
)

id=input("enter the id")
temperature=float(input("enter the temp"))
humidity=float(input("enter the humidity"))
gas_value=input("enter the gas_value")

query=f"insert into sensor_data(id,temperature,humidity,gas_value) values (%s,%s,%s,%s)"
c1=connection.cursor()
c1.execute(query,(id,temperature,humidity,gas_value))
connection.commit()
print(f"data written")
c1.close()
connection.close()


