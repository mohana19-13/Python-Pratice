#Looping satements:looping statements are used to execute block of code repeadetly until its condition is satisfied.It is also called Iterative Statements.
'''Types of loops
1.for loop:
2.while loop:
3.nested loops'''
for i in range(0,10):
    print(i)

for i in range(1,20,2):
    print(i)

a=[4,44,444,4444,44444,444444]
for i in a:
    print(i)

b="Python"
for i in b:
    print(i)
#Nested for 
for i in range(1,5):
    for j in range(1,10):
        print(i+j)    

#While Loop
p=10
while p<20:
    print("hii",p)
    p+=1
    
    
#Pratice Probelms
for i in range(0,10):
    print(i)
