#From a list of integers, use filter() to select even numbers, then use map() to square them.
def even_square():
    list1=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        list1.append(num)
    
    list1_a=lambda n:n%2==0
    even_list=list(filter(list1_a,list1))
    list1_b=lambda n:n**2
    square_list=list(map(list1_b,even_list))
    print(f"original list = {list1}")
    print(f"even element in list = {even_list}")
    print(f"square of even no. = {square_list}")
even_square()