#elif-to test for multiple condition
"""
if..elif..else
if condition1:
    block of code to be executed if condition1 is true
elif condition2:
    block of code to be executed if condition2 is true
else:
    #block of code to be executed if neither of the conditions are true
"""
#a program that asks user marks then prints the grade
#80-100 -A
#70-80 -B
#60-70 -C
#50-60 -D
#else fail
marks=int(input("Enter marks: "))
if marks>=80 and marks<=100:
    print("GRADE A")
elif marks>=70 and marks<80:
    print("GRADE B")
elif marks>=60 and marks<70:
    print("GRADE C")
elif marks>=50 and marks<60:
    print("GRADE D")
else:
    print("GRADE F")
#program that asks user for age then
#18-25 young adult
#25-40 adult
#40-60 mature adult
#>60 elderly
#<18 baby
age=int(input("Enter age: "))
if age<18:
    print("Baby")
elif age>=18 and age<25:
    print("Young Adult")
elif age>=25 and age<40:
    print("Adult")
elif age>=40 and age<60:
    print("Mature Adult")
elif age>=60 and age<100:
    print("Elderly")
else:
    print("Fossil:)")