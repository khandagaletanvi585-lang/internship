def greater():
    list=[]
    num=int(input("enter no of element : "))
    for n in range(num):
        n=(int(input("element : ")))
        list.append(n)
    print(f"list = {list}")
    list2=[]
    for n in list:
        if n>=10:
         list2.append(n)
    print(f"only containing greater than 10 : {list2}")
greater()
