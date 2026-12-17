num1=int(input("enter the num1 : "))
num2=int(input("enter the num2 : "))
print(f"num1 = {num1} num2 = {num2}")
op=input("Enter the operator(+,-,*,/) : ")
def calculator(num1,num2):
    if(op=='+'):
        return print(f"num1 + num2 = {num1+num2}")
    elif(op=='-'):
        return print(f"num1 - num2 = {num1-num2}")
    elif(op=='*'):
        return print(f"num1 * num2 = {num1*num2}")
    elif(op=='/'):
        return print(f"num1 / num2 = {num1/num2}")
    else:
        return print(f"invalid choice..")
calculator(num1,num2)
