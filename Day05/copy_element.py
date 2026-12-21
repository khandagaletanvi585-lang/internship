def copy_ele():
    list=[]
    n=int(input("enter no of element : "))
    for i in range(n):
        num=int(input("element : "))
        list.append(num)
    print(f"list = {list}")
    copied_list=[]
    for i in list:
        copied_list.append(i)
    print(f"copied list = {copied_list}")
copy_ele()