#Create a set containing the squares of numbers from 1 to 10. 
def square():
    set_1=set()
    i=0
    for i in range(10):
        i+=1
        i*=i
        set_1.add(i)
    print(f"square from 1 to 10 : {set_1}")
square()