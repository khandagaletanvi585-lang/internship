age=int(input("enter the user age : "))
print(f"age = {age}")
def vote_fun():
    if age<=18:
     return print(f"person is not eligible for voting")
    else:
     return print(f"person is eligible for voting")
vote_fun()