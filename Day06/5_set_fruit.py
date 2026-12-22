#Create a set of fruits. Add three new fruits and remove two 
#existing fruits.
def fruit():
    set_1=set()
    n=int(input("enter the no of fruits : "))
    for num in range(n):
        num=str(input("fruits : "))
        set_1.add(num) 
    print(f"set_1 = {set_1}")
    print(f"-"*80)
    print(f"add 3 fruits")
    for num in range(3):
        num=str(input("fruits : "))
        set_1.add(num)
    print(f"updated set : {set_1}")
    print(f"-"*80)
    print(f"delete 2 fruits")
    for num in range(2):
        num=str(input("delete fruit : "))
        set_1.remove(num)
    print(f"updated set : {set_1}")



fruit()