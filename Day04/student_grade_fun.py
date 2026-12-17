marks=int(input("enter marks: "))
print(f"marks = {marks}")
def grade_fun():
    if marks>=90:
     return print(f"grade : A")
    elif avg>=75 :
     return print(f"grade : B")
    elif avg>50 :
     return print(f"grade : c")
    else:
     return print(f"grade : F")
grade_fun()
