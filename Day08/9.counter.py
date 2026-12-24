#Create a class Counter with a value starting at 0.
#Add methods to:increment decrement display value
class counter:
    def __init__(self):
        pass
    def display_count(self):
    
        self.num=int(input("enter the range num : "))
        for self.n in range(self.num):
            self.n+=1
            print(f"increamented value is : {self.n}")
        print(f"-"*80)
        self.num1=int(input("enter the value to decreament : "))
        for self.n1 in range(self.num1):
            self.n-=1
            print(f"decreament value is : {self.n}")
        print(f"-"*80)
c1=counter()
c1.display_count()

        
        