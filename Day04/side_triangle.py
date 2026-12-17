a=int(input("enter the first side : "))
b=int(input("enter the second side : "))
c=int(input("enter the third side : "))
print(f"first side : {a} second side : {b} third side : {c}")
def triangle():
    if(a>0 and b>0 and c>0 and a+b>c and a+c>b and b+c>a):
        return print(f"triangle is valid")
    else:
        return print(f"triangle is not valid")
triangle()