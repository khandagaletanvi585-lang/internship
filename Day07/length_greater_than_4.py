#Given a list of strings, use filter()
#to keep only strings with length greater than 4.
def str_len():
    list1=["ABC","PQRS","Trupti","gayatri"]
    str_a=lambda n:len(n)>4
    str_list=list(filter(str_a,list1))
    print(f"original list = {list1}")
    print(f"string greater than 4 = {str_list}")
str_len()