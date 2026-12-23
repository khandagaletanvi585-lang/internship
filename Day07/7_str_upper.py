#Use map() to convert a list of strings to uppercase
def uppercase():
    list1=["tanvi","trupti","gayatri","maithili","eshita","sanskruti"]
    print(f"list = {list1}")
    upper_c=lambda n : n.upper()
    list_upper=list(map(upper_c,list1))
    print(f"list in upper case : {list_upper}")
uppercase()