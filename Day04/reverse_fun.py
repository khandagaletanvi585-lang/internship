num = int(input("Enter a 4-digit number: "))
d1 = num // 1000         
d2 = (num // 100) % 10    
d3 = (num // 10) % 10     
d4 = num % 10
def rev_fun():
    rev = (d4 * 1000) + (d3 * 100) + (d2 * 10) + d1
    return print(f"{rev}")
rev_fun()