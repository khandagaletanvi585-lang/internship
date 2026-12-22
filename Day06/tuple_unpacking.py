#Tuple Unpacking 
# - Create a tuple containing a person's name, age, and city.
#  - Unpack the tuple into t
def unpack():
    tp1=("Tanvi",20,"sangli")
    print(f"person packing : {tp1}")
    name=tp1[0]
    age=tp1[1]
    city=tp1[2]
    print(f"-"*80)
    print(f"tuple unpacking : ")
    print(f"name : {name}")
    print(f"age : {age} ")
    print(f"city : {city}")  #unpack the tuple
unpack()
