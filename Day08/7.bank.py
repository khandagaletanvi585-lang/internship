#Create a class BankAccount with:account number balance
#Add methods to deposit and withdraw money
class bank:
    def __init__(self):
        print(f"inside bank class")
    def input_details(self):
        self.acc_no=int(input("Enter the acc no : "))
        self.balance=float(input("enter the balance : "))
    def deposit(self):
        self.dep=float(input("enter the deposit : "))
        self.total=self.balance+self.dep
        return print(f"total balance after dposit = {self.total}")
    def withdraw(self):
        self.wit=float(input("enter the withdraw : "))
        if(self.balance>self.wit):
         return print(f"total balance after withdraw : {self.total - self.wit}")
        else:
            print(f"you dont have enough money to withdraw")            
b1=bank()
b1.input_details()
b1.deposit()
b1.withdraw()