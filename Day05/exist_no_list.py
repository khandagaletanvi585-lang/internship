def exist():
 found=False
 list1=[]
 n=int(input(f"Enter how many elements in list : "))
 for i in range(n):
  num = int(input(f"enter the list : "))
  list1.append(num) 
 print(f"list = {list1}")
 x=int(input("enter the no.."))
    

 for num in list1:
  if num==x:
    found=True
    break
 if found:
  print(f"{x} is exist")
 else:
  print(f"{x} is not exist")
exist()


