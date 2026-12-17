str=str(input("enter the string : "))
def vowel_fun(str):
    count=0
    for str in str:
        if str in"AEIOUaeiou":
            count+=1
    return count
count = vowel_fun(str)
print(f"count of vowel = {count}")

           
