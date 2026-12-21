def remove():
    list=[]
    num=int(input("enter no of element"))
    for n in range(num):
        n=int(input("element : "))
        list.append(n)
    print(f"list : {list}")
    list.clear()
    print(f"list after clear : {list}")
remove()