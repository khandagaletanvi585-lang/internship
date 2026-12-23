#Given a list of temperatures in Celsius, use map()
#to convert them to Fahrenheit.
#Formula: F = (C × 9/5) + 32
def temp():
    list1=[1,2,3,4,5,6,7,8,9,10]
    f=lambda n:(n * 9/5) + 32
    far=list(map(f,list1))
    print(f"temperature in celcius : {list1}")
    print(f"temperature in fahrenheit : {far}")
temp()