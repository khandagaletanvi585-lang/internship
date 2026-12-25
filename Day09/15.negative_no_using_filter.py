#Given a list of numbers, use filter() to extract negative numbers.
def neg():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        list1.append(num)
    neg_a=lambda n : n<0
    neg_list=list(filter(neg_a,list1))
    print(f"list1 = {list1}")
    print(f"only neg no. = {neg_list}")
neg()