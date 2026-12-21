def reverse():
    list=[]
    num=int(input("enter the no of element : "))
    for n in range(num):
        n=int(input("element : "))
        list.append(n)
    print(f"list = {list}")
    list2=[]
    for n in list:
        list2.insert(0,n)
    print(f"reverse_list = {list2}")
reverse()