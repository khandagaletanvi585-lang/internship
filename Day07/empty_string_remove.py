#Use filter() to remove empty strings from a list
def string_remove():
    list1=["","tanvi","trupti","","gayatri"]
    string_a=lambda n : len(n)>0
    string_list=list(filter(string_a,list1))
    print(f"oringinal list = {list1}")
    print(f"after removing empty string = {string_list}")
string_remove()
