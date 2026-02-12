#conditional statements
"""
if statement--specifies a block of code to be executed if a given condition is true
if condition:
    block of code to be executed if condition is true
"""
m=10
if m<5:
    print(f"{m} is less than 20")
#if...else
"""
if condition:
    block of code to be executed if condition is true:
else:
    block of code to be executed if condition is false:
"""
age=12
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")
#get user input and check if they are eligible to drive
user_age=int(input("Enter your age"))
if user_age>=18:
    print("you are eligible to drive")
else:
    print("you are not eligible to drive")
#a program that asks user to enter a number
#and checks if number is even or odd evennum%2==0
num=int(input("Enter a number"))
if num%2==0:
    print(f"{num} is even")
else:
    print(f"{num} is odd number")
#a program that asks user for two numbers and checks the greater of the two
#a program that asks user for number and checks if its positive,negative or zero
#p1
x=int(input("Enter a number"))
y=int(input("Enter another number"))
if x>y:
    print(f"{x} is greater than {y}")
elif x<y:
    print(f"{x} is less than {y}")
#p2
num=int(input("Enter a number"))
if num==0:
    print(f"{num} is zero")
elif num>0:
    print(f"{num} is positive")
elif num<0:
    print(f"{num} is negative")