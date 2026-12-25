#Given a list of integers, use filter() to extract all odd numbers.
def odd():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        list1.append(num)
    odd_a=lambda n: n%2==1
    odd_list=list(filter(odd_a,list1))
    print(f"list1 = {list1}")
    print(f"even list = {odd_list}")
odd()