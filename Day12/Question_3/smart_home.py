from flask import Flask, request
from database import execute_query,execute_select
server=Flask(__name__)
@server.get('/')
def homepage():
    return "<html><body><h>smart home IoT application</h></body></html>"
@server.post('/add')
def add_data():
    light_status=request.form.get('light_status')
    fan_status=request.form.get('fan_status')
    temperature=request.form.get('temperature')
    query=f"insert into sensor_data(light_status,fan_status,temperature) values ('{light_status}','{fan_status}','{temperature}')"
    execute_query(query)
    return "data added successfully"
@server.get('/get')
def display_data():
    query=f"select * from sensor_data"
    data= execute_select(query)
    return f"data = {data}"

@server.get('/status')
def status():
    query="select light_status,fan_status,temperature from sensor_data order by date_time desc limit 1"
    data=execute_select(query)
    return f" current_status = {data}"

if __name__=='__main__':
    server.run(host='0.0.0.0',port=4000,debug=True)