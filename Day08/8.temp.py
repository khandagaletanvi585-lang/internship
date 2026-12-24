#Create a class Temperature with a Celsius value.
#Add a method to convert it to Fahrenheit.
class temperature:
    def __init__(self):
        pass
    def input_temp(self):
        self.celcius=float(input("enter the temperature : "))
    def cal_fah(self):
        return print(f"convert it to fahrenheit : {(self.celcius*1.8)+32}")
t1=temperature()
t1.input_temp()
t1.cal_fah()