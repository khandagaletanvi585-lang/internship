year=int(input("enter the year : "))
print(f"year = {year}")
def leap_fun():
    if (year%4==0 and year%100!=0):
     return print(f"{year} is leap year...")
    else:
     return print(f"{year} is not leap year..")
leap_fun()   