#Given two lists of numbers, use map()
#to create a new list containing the sum of corresponding elements.
def sum():
    list1=[1,2,3,4,5,6,7,8,9,10]
    list2=[1,3,3,3,2,3,2,3,2,3]
    print(f"list1 = {list1}")
    print(f"list2 = {list2}")
    sum1=lambda n1,n2:n1+n2
    sum_element=list(map(sum1,list1,list2))
    print(f"sum of two list = {sum_element}")
sum()