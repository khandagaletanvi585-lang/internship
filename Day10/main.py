from sensor_reading import soil_moisture
from database import execute_select
s1=soil_moisture()
while True:
 print(f"1. add data  ")
 print(f"2. update data  ")
 print(f"3. select threshold level  ")
 print(f"4. delete selected data  ")
 print(f"5. display all data  ")
 print(f"6. exit.......")
 choice = int(input("enter your choice.... "))

 if choice==1:
    s1.add_data()

 elif choice==2:
    s1.update_data()
    
 elif choice==3:
    s1.threshold_data()
    
 elif choice==4:
    s1.delete_data()
    
 elif choice==5:
    query="select * from soil_moisture"
    logs = execute_select(query)
    print("sensor's log = ",logs)
 elif choice==6:
    print(f"exit....")
    break
 else:
    print(f"invalid choice")

#s1.add_data()
#s1.update_data()
#s1.threshold_data()
#s1.delete_data()

