num=int(input("enter a number:"))
for i in range(num,0,-1):
    print(f"multiplication table of: {i}")
    for j in range(1,11):
         print(f"{i} x {j} = {i*j}")