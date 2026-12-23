#Use map() to calculate the cube of each number in a list
def cube_element():
    list1=[1,2,3,4,5,6,7,8,9,10]
    cube_e=lambda n : n**3
    cune_el=list(map(cube_e,list1))
    print(f"list = {list1}")
    print(f"cube of list = {cune_el}")
cube_element()