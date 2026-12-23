def add_5():
    list1=[1,2,3,4,5,6,7,8,9,10]
    a=lambda n : n+5
    list_add_5=list(map(a,list1))
    print(f"original list = {list1}")
    print(f"after adding 5 in list = {list_add_5}")
add_5()