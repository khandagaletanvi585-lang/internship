from flask import Flask, request
from database import execute_query,execute_select
server = Flask(__name__)
@server.get('/')
def homepage():
 return "Smart Agriculture IoT Application"

@server.post('/add')
def add_data():
 sensor_id=request.form.get('sensor_id')
 moisture_level=request.form.get('moisture_level')
 query=f"insert into soil_moisture(sensor_id,moisture_level) values ('{sensor_id}','{moisture_level}');"
 execute_query(query)
 return f"data added with id {sensor_id} successfully...!"

@server.get('/get')
def display_data():
 query=f"select * from soil_moisture;"
 data=execute_select(query)
 return f"sensor data : {data}"

@server.put('/update')
def update_data():
 sensor_id=request.form.get('sensor_id')
 moisture_level=request.form.get('moisture_level')
 query=f"update soil_moisture set moisture_level={moisture_level} where sensor_id={sensor_id}"
 execute_query(query)
 return f"id {sensor_id} updated successfully"

@server.delete('/delete')
def delete_data():
 sensor_id=request.form.get('sensor_id')
 query=f"delete from soil_moisture where sensor_id={sensor_id}"
 execute_query(query)
 return f"id {sensor_id} deleted successfully"

@server.get('/threshold')
def threshold_data():
 tre_moisture_level=request.form.get('tre_moisture_level')
 query=f"select * from soil_moisture where moisture_level <= {tre_moisture_level};"
 data=execute_select(query)
 return f"below threshold level = {data}"

if __name__=='__main__':
 server.run(host='0.0.0.0',port=4000,debug=True)