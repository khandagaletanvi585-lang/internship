def even():
    list=[]
    num=int(input("enter no of element : "))
    for n in range(num):
        n=(int(input("element : ")))
        list.append(n)
    print(f"list = {list}")
    list2=[]
    for n in list:
        if n%2==0:
         list2.append(n)
    print(f"even no list : {list2}")
even()
