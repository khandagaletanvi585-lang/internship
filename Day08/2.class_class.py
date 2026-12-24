class car:
    def __init__(self,brand:str,model:str):
        self.brand=brand
        self.model=model
    def print_details(self):
        print(f"brand : {self.brand}")
        print(f"model : {self.model}")
c1=car("Mahindra","scorpio")
c2=car("Toyota","Fortuner")
c1.print_details()
print(f"-"*80)
c2.print_details()

