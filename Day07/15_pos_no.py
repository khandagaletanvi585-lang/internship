def pos():
    list1=[1,2,-4,-2,0,1,6,-5,3,-2,-1,-9]
    pos_a=lambda n : n>0
    pos_list=list(filter(pos_a,list1))
    print(f"list1 = {list1}")
    print(f"only pos no. = {pos_list}")
pos()