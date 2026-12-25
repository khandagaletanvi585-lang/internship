#Given a list of names, use map() to return the length of each name.
def length():
    name=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=str(input("enter the string : "))
        name.append(num)
    length_1=lambda n:len(n)
    length_s=list(map(length_1,name))
    print(f"names : {name}")
    print(f"length of name : {length_s}")
length()