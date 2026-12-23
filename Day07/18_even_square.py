def even_square():
    list1=[1,2,3,4,5,6,7,8,9,10]
    list1_a=lambda n:n%2==0
    even_list=list(filter(list1_a,list1))
    list1_b=lambda n:n**2
    square_list=list(map(list1_b,even_list))
    print(f"original list = {list1}")
    print(f"even element in list = {even_list}")
    print(f"square of even no. = {square_list}")
even_square()