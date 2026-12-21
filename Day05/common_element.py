def common():
    list=[]
    n=int(input("enter no of element list : "))
    for num in range(n):
        num=int(input("element : "))
        list.append(num)
    print(f"list : {list}")
    list_2=[]
    
    print(f"enter the element of list_2 ...........")
    for num2 in range(n):
        num=int(input("element: "))
        list_2.append(num)
    print(f"list_2 : {list_2}")
    i=0
    x=0
    for i in range(n):
        for x in range(n):
         if list[i]==list_2[x]:
             print(f"common element : {list_2[x]}")



common()
