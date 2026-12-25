#Given two lists of equal length, use map() to create a new list containing the product of corresponding
#elements
def product():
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
    product1=lambda n1,n2:n1*n2
    product_element=list(map(product1,list1,list2))
    print(f"product of two list = {product_element}")
product()