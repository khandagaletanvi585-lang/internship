#Given a list of integers, use map() to create a new list containing the square of each number
def square():
    numbers=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        numbers.append(num)

    sqr=lambda n : n**2
    square_list=list(map(sqr,numbers))
    
     
    print(f"original list : {numbers}")
    print(f"square_list : {square_list}")
square()