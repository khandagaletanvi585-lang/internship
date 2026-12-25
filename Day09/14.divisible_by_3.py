#Given a list of numbers, use filter() to extract numbers divisible by 3.
def divisible():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        list1.append(num)
    divisible_by__3=lambda n : n%3==0
    divisible_by_3=list(filter(divisible_by__3,list1))
    print(f"original list = {list1}")
    print(f"divisible by 3 = { divisible_by_3}")
divisible()