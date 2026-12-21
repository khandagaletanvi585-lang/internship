def even():
    list=[]
    num=int(input("enter no of element : "))
    for n in range(num):
        n=(int(input("element : ")))
        list.append(n)
    print(f"list = {list}")
    element=int(input("enter the element : "))
    frequency=0
    list2=[]
    for n in list:
        if n==element:
          frequency+=1
    print(f"frequency of {element} in list = {frequency}")
even()
