sub1=int(input("enter sub1: "))
sub2=int(input("enter sub2: "))
sub3=int(input("enter sub3: "))
avg=(sub1+sub2+sub3)/3
print(f"average = {avg}")
if avg>=90 and avg<=100:
    print(f"grade : A")
elif avg>80 :
    print(f"grade : B")
elif avg>70 :
    print(f"grade : c")
elif avg>60 :
    print(f"grade : D")
elif avg >=50:
    print(f"grade : F")
else:
    print(f"grade : Fail")
