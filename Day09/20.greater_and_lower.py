#From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert them
#to lowercase
def str_len():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=str(input("enter the string : "))
        list1.append(num)
    str_a=lambda n:len(n)>3
    str_list=list(filter(str_a,list1))
    lower_c=lambda n : n.lower()
    list_lower=list(map(lower_c,str_list))
    print(f"original list = {list1}")
    print(f"string greater than 4 = {str_list}")
    print(f"list in lower case : {list_lower}")
str_len()