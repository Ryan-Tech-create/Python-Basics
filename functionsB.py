#function with return keyword returns a value
def addTwoNumbers(num1,num2):
    sum=num1+num2
    return sum
#calling the function and storing the returned value in a variable
result = addTwoNumbers(10,5)
print( "The sum is",result)
#way 2
print( addTwoNumbers(70,50))
#function that multiples two numbers
def multiply(m,n):
    return m*n
#calling the function
product = multiply(11,35)
print( "The product is",product)
#function that determines even or odd number
def even_odd(n):
    if n%2==0:
        print(n,"is Even")
    else:
        print(n,"is Odd")
even_odd(10)
even_odd(21)
#a function that prints student name and course
def student_info(name,course):
    return f"student name is {name} and is studying {course}"
#calling function
print(student_info( "Ryan","Python"))
#a function that finds maximum of two numbers
def maximum(c,d):
    return max(c,d)
#calling the function
print(maximum(10,20))