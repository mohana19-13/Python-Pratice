#Conditional statements:these statements are based on the certain conditions.it is also called decision making statements.
"""They are 4 types of conditional statements in python:
1.if
2.if-else
3.elif
4.nested if
"""
#if statement
age=18
if age>=18:
        print("you can vote",age)
        
#if-else
marks=40
if marks>50:
    print("congratulations you passed")
else:
    print("sorry you failed!")
        
#elif
msg="hell"
if msg=="hii":
    print("hii")
elif msg=="hello":
    print("hello")
else:
    print("pora pandhi")
#Nested if
mm=18
dd=2004
if mm==18:
    if dd==2004:
        print("you are eligible to vote")
    else:
        print("you are eligible but check the year")
else:
    print("You are not eligible")
#Ex-2
if True:
    print("outer IF")
    if True:
        print("Inner If")
    else:
        print("Inner if")
        
else:
    print("outer IF")