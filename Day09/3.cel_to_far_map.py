#Given a list of temperatures in Celsius, use map() to convert them into Fahrenheit.
#Formula: F = (C × 9/5) + 32
def temp():
    list1=[]
    celcius=int(input("enter the number : "))
    for num in range(celcius):
        num=float(input("enter the temperature : "))
        list1.append(num)
    f=lambda n:(n * 9/5) + 32
    far=list(map(f,list1))
    print(f"temperature in celcius : {list1}")
    print(f"temperature in fahrenheit : {far}")
temp()