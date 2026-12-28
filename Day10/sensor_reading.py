from database import execute_query,execute_select
class soil_moisture:
    def __init__(self,sensor_id=0,moisture_level=0.0):
        self.__sensor_id=sensor_id
        self.__moisture_level=moisture_level
    def accept_reading(self):
        self.__sensor_id=int(input("enter sensor id : "))
        self.__moisture_level=float(input("enter moisture level : "))
    def display_reading(self):
        print(f"sensor id = {self.__sensor_id}") 
        print(f"moisture level = {self.__moisture_level}")
    def add_data(self):
        self.accept_reading()
        query=f"insert into soil_moisture(sensor_id,moisture_level) values ({self.__sensor_id},{self.__moisture_level});"
        execute_query(query)
    def update_data(self):
         self.__sensor_id=int(input("enter sensor id to update : "))
         self.__moisture_level=float(input("enter moisture level to update : "))
         query=f"update soil_moisture set moisture_level={self.__moisture_level} where sensor_id={self.__sensor_id}"
         execute_query(query)
         print(f"updated successfully")
    def delete_data(self):
        self.__sensor_id=int(input("enter id to delete : "))
        query=f"delete from soil_moisture where sensor_id = {self.__sensor_id}"
        execute_query(query)
        print(f"deleted successfully")
    def threshold_data(self):
        self.__tre_moisture_level=float(input("enter threshold level : "))
        query = f"select * from soil_moisture where moisture_level<={self.__tre_moisture_level}"
        data=execute_select(query)
        for i in data:
            print(i)
        print(f"selected readings successfully")
   
       
