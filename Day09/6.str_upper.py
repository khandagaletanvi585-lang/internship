#Given a list of strings, use map() to convert all strings to uppercase.
def uppercase():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=str(input("enter the string : "))
        list1.append(num)
        
    print(f"list = {list1}")
    upper_c=lambda n : n.upper()
    list_upper=list(map(upper_c,list1))
    print(f"list in upper case : {list_upper}")
uppercase()