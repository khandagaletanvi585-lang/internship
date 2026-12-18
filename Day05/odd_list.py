def odd():
 list1=[]
 n=int(input(f"Enter how many elements in list : "))
 for i in range(n):
  num = int(input(f"enter the list : "))
  list1.append(num) 
 print(f"list = {list1}")
    
 count=0
 for num in list1:
  if num%2==1:
     count+=1
 print(f"count of odd no : {count}")
odd()


