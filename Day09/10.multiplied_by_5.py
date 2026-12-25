#Given a list of numbers, use map() to return a list where each number is multiplied by 5
def mul():
    numbers=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        numbers.append(num)
    
    multiply=lambda n:n*5
    mul_10=list(map(multiply,numbers))
    print(f"original list : {numbers}")
    print(f"after multiply by 5 : {mul_10}")
mul()