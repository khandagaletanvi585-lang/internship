num=int(input("Enter the number..."))
print(f"num = {num}")
def num_func():
    if(num>0):
     return print(f"positive.")
    elif(num<0):
     return print(f"negative.")
    else:
     return print(f"zero.")
num_func()
