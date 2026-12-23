#Use filter() to create a list of even numbers from a given list
def even():
    list1=[1,2,3,4,5,6,7,8,9,10]
    even_a=lambda n: n%2==0
    even_list=list(filter(even_a,list1))
    print(f"list1 = {list1}")
    print(f"even list = {even_list}")
even()