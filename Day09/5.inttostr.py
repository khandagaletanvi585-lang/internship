#Given a list of integers, use map() to convert all numbers into strings.
def inttostr():
    numbers=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        numbers.append(num)
    
    string_c=lambda n : str(n)
    string_cn=list(map(string_c,numbers))
    print(f"string = {string_cn} type = {type(string_cn)}")
    print(f"int = {numbers} type = {type(numbers)}")
inttostr()