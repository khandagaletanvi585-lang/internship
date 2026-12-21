def merge():
    list=[]
    num=int(input("enter the no of element : "))
    for n in range(num):
        n=int(input("element : "))
        list.append(n)
    print(f"list = {list}")
    list_2=[]
    print(f"enter the element of list 2........")
    for n in range(num):
        n=int(input("element : "))
        list_2.append(n)
    print(f"list_2 = {list_2}")
    merge_list=[]
    for i in list:
     merge_list.append(i)
    for i in list_2:
       merge_list.append(i)
    print(f"list after merge : {merge_list}")
merge()