def square():
    numbers=[1,2,3,4,5,6,7,8,9,10]
    sqr=lambda n : n**2
    square_list=list(map(sqr,numbers))
    print(f"original list : {numbers}")
    print(f"square_list : {square_list}")
square()