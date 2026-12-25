#From a list of numbers, use filter() to select numbers greater than 10, then use map() to double them.
def double():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        list1.append(num)

    list1_a=lambda n:n>10
    greater_10=list(filter(list1_a,list1))
    list1_b=lambda n:n*2
    double1=list(map(list1_b,greater_10))
    print(f"original list : {list1}")
    print(f"elements greater than 10 : {greater_10}")
    print(f"double the greater no. = {double1}")
double()