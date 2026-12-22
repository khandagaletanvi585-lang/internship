#Tuple Creation 
# - Create a tuple containing 10 numbers. 
# - Display the first and last elements.
#  - Display the tuple in reverse order. 
# - Find its length.
def tuple_creation():
    tp1=(1,2,3,4,5,6,7,8,9,10)
    print(f"tuple contains 10 no : {tp1}")
    print(f"-"*80)
    v1,*v2,v3=tp1   #unpacking and packing
    print(f"first element in tuplre = {v1}")
    print(f"last element in tuple = {v3}")
    print(f"-"*80)
    print(f"reversed tuple : {tp1[10::-1]}") 
    print(f"-"*80)      
    print(f"length of tuple : {len(tp1)}")
tuple_creation()
