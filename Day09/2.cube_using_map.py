#Given a list of integers, use map() to create a new list containing the cube of each number.
def cube():
    numbers=[]
    n1=int(input("enter the number :"))
    for num in range(n1):
        num=int(input("enter the input : "))
        numbers.append(num)

    cube=lambda n : n**3
    cube_list=list(map(cube,numbers))
    
     
    print(f"original list : {numbers}")
    print(f"cube_list : {cube_list}")
cube()