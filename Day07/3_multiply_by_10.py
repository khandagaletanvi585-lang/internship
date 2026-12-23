#Use map()to multiply each element of a list by 10.
def mul():
    numbers=[1,2,3,4,5,6,7,8,9,10]
    multiply=lambda n:n*10
    mul_10=list(map(multiply,numbers))
    print(f"original list : {numbers}")
    print(f"after multiply by 10 : {mul_10}")
mul()