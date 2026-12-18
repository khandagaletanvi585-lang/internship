def asc():
    list=[]
    n=int(input("enter the no. of list : "))
    for num in range(n):
        num=int(input("enter the element..."))
        list.append(num)
    print(f"list = {list}")
    print("-"*80)
    list.sort(reverse=True)
    print(f"sorted list: {list}")
    print(f"second largest number is {list[1]}")

asc()