salary=int(input("Enter the Salary : "))
def calculate_salary():
    HRA=0.20*salary
    DA=0.10*salary
    gross_salary=salary+HRA+DA
    if(gross_salary>50000):
        bonus = salary*0.05
    else:
        bonus= salary*0.02
    final_salary=gross_salary + bonus
    print(f"salary : {salary}")
    print(f"gross_salary : {gross_salary}")
    print(f"bonus : {bonus}")
    print(f"final_salary : {final_salary}")
calculate_salary()

    
       
