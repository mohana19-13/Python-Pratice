#factorial of a number
num=int(input("enter number"))
fact=1
for i in range(1,num+1):
    fact=fact*i
print(fact)
#count the digits in a number
n=1234587
n=str(n)
count=0
for i in n:
    count+=1
print(count)
#Reversing a number
nu=12345
rev=0
while nu>0:
    temp=nu%10
    rev=rev*10+temp
    nu=nu//10
print(rev)
#find sum of numbers
nun=1234
sum=0
while nun>0:
    tem=nun%10
    sum=sum+tem
    nun=nun//10
print(sum)
#Palindrome number
m=int(input("enter number"))
org=m
reve=0
while m>0:
    temp=m%10
    reve=reve*10+temp
    m=m//10
print(reve)
if(reve==org):
    print("palindrome") 
else:
    print("Nota palindrome")   
