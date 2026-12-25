#Given a list of integers, use filter() to extract all even numbers
def even():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        list1.append(num)
    even_a=lambda n: n%2==0
    even_list=list(filter(even_a,list1))
    print(f"list1 = {list1}")
    print(f"even list = {even_list}")
even()