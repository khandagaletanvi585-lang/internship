#Given a list of numbers, use filter() to extract numbers greater than 50
def greater():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        list1.append(num)

    greater_a=lambda n: n>50
    greater_list=list(filter(greater_a,list1))
    print(f"list1 = {list1}")
    print(f"greater than 50 list = {greater_list}")
greater()