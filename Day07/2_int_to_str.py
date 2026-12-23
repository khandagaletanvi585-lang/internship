def inttostr():
    numbers=[1,2,3,4,5,6,7,8,9,10]
    string_c=lambda n : str(n)
    string_cn=list(map(string_c,numbers))
    print(f"string = {string_cn} type = {type(string_cn)}")
    print(f"int = {numbers} type = {type(numbers)}")
inttostr()