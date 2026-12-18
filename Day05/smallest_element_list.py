def  large():
    list1=[1,32,43,21,43]
    print(f"list1 : {list1}")
    smallest=list1[0]
    for i in list1:
        if i<smallest:
            smallest=i
    print(f"{smallest}")


large()

