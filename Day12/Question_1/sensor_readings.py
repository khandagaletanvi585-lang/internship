from flask import Flask, request, jsonify
from database import execute_query, execute_select
server = Flask(__name__)
@server.get('/')
def hemepage():
    return "sensor_readings"
@server.route('/sensor', methods=['GET','POST','PUT','DELETE'])
def sensor():
    if request.method=='POST':
        id=request.get_json().get('id')
        temperature=request.get_json().get('temperature')
        humidity=request.get_json().get('humidity')
        query=f"insert into sensor_data (id,temperature,humidity) values ('{id}','{temperature}','{humidity}')"
        execute_query(query)
        extra_msg=f"sensor id {id} added successfully"
    elif request.method=='PUT':
         id=request.get_json().get('id')
         temperature=request.get_json().get('temperature')
         humidity=request.get_json().get('humidity')
         query=f"update sensor_data set temperature = {temperature}, humidity = {humidity} where id={id}"
         execute_query(query)
         extra_msg=f"sensor id {id} updated successfully"
    elif request.method=='DELETE':
         id = request.get_json().get('id')
         query = f"delete from sensor_data where id = {id}"
         execute_query(query)
         extra_msg=f"sensor id {id} deleted"
    elif request.method=='GET':
        thre_temperature=request.args.get('thre_temperature',type=float)

        if  thre_temperature is not None:
            query=f"select * from sensor_data where temperature < {thre_temperature}"
        else:
          query="select * from sensor_data"
        data=execute_select(query)
        extra_msg=f"{data}"
       
    custom_response={"Response code":200 , 
                     "Response msg":"OK",
                     "extra msg": extra_msg}
    return jsonify(custom_response)
if __name__=="__main__":
    server.run(host='0.0.0.0',port=5000, debug=True)

       


