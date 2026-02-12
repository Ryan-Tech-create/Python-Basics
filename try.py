#try ..except
"""
    #block of code that might cause an error
except:
    #code that runs if error happens
"""
try:
    num = int(input("Enter a number:"))
    print(70 / num)
except ZeroDivisionError:
    print("You cannot divide a number by zero")
