#Use map()to find the length of each string in a list of names.
def length():
    name=["XYZ","ABC","PQR"]
    length_1=lambda n:len(n)
    length_s=list(map(length_1,name))
    print(f"names : {name}")
    print(f"length of name : {length_s}")
length()