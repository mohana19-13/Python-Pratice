
#Print numbers from 1 to 10 using a for loop.
for i in range(0,11):
    print(i)
#Print numbers from 10 to 1 in reverse order. 
for p in range(10,-1,-1):
    print(p)
#Print all even numbers from 1 to 50.
for i in range(1,51):
    if i%2==0:
        print(i)
#Print all odd numbers from 1 to 50.
for  i in range(1,51,):
    if i%2!=0:
        print(i)
#Print the multiplication table of 5.
for i in range(1,10):
    print(5,"x",i,"=",5*i)
#Print the multiplication table of a number entered by the user.
num=int(input("enter number"))
for i in range(1,11):
    print(num,"x",i,"=",num*i)
#Find the sum of numbers from 1 to 100.
total=0
for i in range(1,101):
    total+=i
print(total)
#Print each character in the word "PYTHON" using a for loop.
b="python"
for char in b:
    print(char)
#Print numbers from 1 to 20 using a while loop.
i=1
while i<=20:
    print(i)
    i+=1
#Find the sum of even numbers from 1 to 50. 
sum=0
for i in range(1,51):
    if i%2==0:
       sum+=i
print(sum) 
