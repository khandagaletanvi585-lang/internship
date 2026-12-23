#Use filter() to extract numbers greater than 50 from a list
def greater():
    list1=[13,2,30,24,57,6,27,8,39,10]
    greater_a=lambda n: n>15
    greater_list=list(filter(greater_a,list1))
    print(f"list1 = {list1}")
    print(f"greater than 15 list = {greater_list}")
greater()