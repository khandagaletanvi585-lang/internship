#Create a set of even numbers from 1 to 20 using a loop.
def even():
    set_1=set()
    i=0
    for i in range(20):
        i+=1
        if(i%2==0):
            set_1.add(i)
    print(f"set_1 = {set_1}")
even() 