#Given two lists of equal length, use map() to create a new list containing the sum of corresponding
#elements.
def sum():
    list1=[]
    list2=[]
    num=int(input("enter the number :"))
    for n1 in range(num):
        n1=int(input("enter the input1 : "))
        list1.append(n1)
    print(f"list1 : {list1}")
    for n2 in range(num):
        n2=int(input("enter the input2 : "))
        list2.append(n2)
    print(f"list1 : {list1}")
    sum1=lambda n1,n2:n1+n2
    sum_element=list(map(sum1,list1,list2))
    print(f"sum of two list = {sum_element}")
sum()