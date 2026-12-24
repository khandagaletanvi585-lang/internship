#Create a class Calculator with methods:add(a, b)
#subtract(a, b)
#multiply(a, b)
#divide(a, b)
class calculator:
    def __init__(self):
        print(f"inside the calculator class")
    def input_num(self):
        self.a=int(input("enter the num1 : "))
        self.b=int(input("enter the num2 : "))
    def add(self):
        print(f"addition : {self.a+self.b}")
    def sub(self):
        print(f"subtraction : {self.a+-self.b}")
    def mul(self):
         print(f"multiplication : {self.a*self.b}")
    def div(self):
            if self.a>self.b:
             print(f"division : {self.a/self.b}")
            else:
               print(f"invalid num 2")
    
c1=calculator()
c1.input_num()
c1.add()
c1.sub()
c1.mul()
c1.div()