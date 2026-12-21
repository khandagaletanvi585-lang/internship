def duplicate():
    list=[]
    n=int(input("enter no of element : "))
    for num in range(n):
        num=int(input("enter the element : "))
        list.append(num)
    print(f"list : {list}")
    unique_list=[]
    for i in list:
        if i not in unique_list:
            unique_list.append(i)

    print(f"list without duplicate : {unique_list}")
duplicate()
