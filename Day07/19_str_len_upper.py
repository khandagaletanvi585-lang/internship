#From a list of strings, use filter()
#to select strings longer than 3 characters, then use map()
#to convert them to uppercase.
def str():
    list1=["abc","pqrs","efgh","mnopq","yz"]
    list1_a=lambda n : len(n)>3
    longer=list(filter(list1_a,list1))
    list1_b=lambda n: n.upper()
    upper_c=list(map(list1_b,longer))
    print(f"original list = {list1}")
    print(f"string longer than 3 : {longer}")
    print(f"string in uppercase = {upper_c}")
str()
