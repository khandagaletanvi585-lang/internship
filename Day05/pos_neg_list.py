def PN():
 list1=[]
 n=int(input(f"Enter how many elements in list : "))
 for i in range(n):
  num = int(input(f"enter the list : "))
  list1.append(num) 
 print(f"list = {list1}")
    
 p_count=0
 n_count=0
 for num in list1:
  if num>0:
     p_count+=1
  else:
    n_count+=1
 print(f"count of pos no : {p_count}")
 print(f"count of neg no : {n_count}")

PN()


