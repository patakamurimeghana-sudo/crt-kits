num=int(input("enter a number:"))
sum=0
for i in range(1,num+1):
    sum=sum+i
    print("the sum of first",num,"numbers is:",sum)
#type-2
num=int(input("enter a number:"))
sum=0
for i in range(1,num+1):
    sum=sum+i
    print(f"the sum of first {num} numbers is:{sum}")