#Given a list of strings, use filter() to remove empty strings.
def string_remove():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=str(input("enter the string : "))
        list1.append(num)
    string_a=lambda n : len(n)>0
    string_list=list(filter(string_a,list1))
    print(f"oringinal list = {list1}")
    print(f"after removing empty string = {string_list}")
string_remove()