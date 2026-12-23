#Given a list of numbers, use filter() to keep only 
# multiples of 5
def multiples():
    list1=[1,2,3,4,5,6,7,8,9,10]
    multiples_a=lambda n : n%5==0
    multiples_of_5=list(filter(multiples_a,list1))
    print(f"original list = {list1}")
    print(f"multiples of 5 = {multiples_of_5}")
multiples()