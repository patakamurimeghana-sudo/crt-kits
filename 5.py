num=int(input("enter a number:"))
for i in range(1,num+1):
    if(i%2!=0):
        print(i)
#type-2
print("_"*35)
num=int(input("enter a number:"))
for i in range(1,num+1,2):
    print(i)