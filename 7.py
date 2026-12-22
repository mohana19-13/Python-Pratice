#fibonacci series
a=0
b=1
for i in range(10):
    print(a)
    c=a+b
    a=b
    b=c
#prime numbers
num=int(input("enter number"))
count=0
for i in range(1,num+1):
    if num%i==0:
        count+=1
if (count==2):
    print("prime number") 
else:
    print("Not a prime number")