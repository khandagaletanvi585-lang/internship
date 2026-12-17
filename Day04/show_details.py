name=str(input("Enter the name : "))
city=str(input("Enter the city : "))
age=int(input("Enter the age : "))
def show_detail():
    print(f"name = {name} age = {age} city = {city.upper()}")
    if age<18:
        print(f"{name} is minor")
    elif age>=18 and age<=59:
        print(f"{name} is minor")
    else:
        print(f"{name} is senior citizen")
    
show_detail()
