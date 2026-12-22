#Create a tuple of 15 numbers and display only the even 
#numbers.
def tuple():
    tp1=(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)
    print(f"tp1 = {tp1}")
    print(f"-"*80)
    print(f"even no in tuple")
    for i in tp1:
        if(i%2==0):
            print(f"{i}")
tuple()