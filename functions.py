#function-performs a specific task
# def function name():
        #block of code
#creating a function
def greet():
    print("Hello Morning")
#calling the function
greet()
#another function
def demo():
    print("This is a Python Function")
#calling the function
demo()
#function with parameters
def greetings(first_name):
    print("Hello Morning", first_name)
#calling the function
greetings("Ryan")
greetings("Ryan")
#function with multiple parameters
def chrome(name,age):
    print(f"Hello {name}, you are {age} years old")
#calling the function
chrome("Ryan",18)
chrome("James",20)
chrome("Zack",21)
#function that calculates area of rectangle
def areaofrectangle(l,w):
    area=l*w
    print(f"Area of Rectangle with length {l} and width {w} is {area}")
#calling the function
areaofrectangle(10,20)
areaofrectangle(27,21)
#function that calculates area of circle 3.14*r*r / 3.14*r**2
def areaofcircle(r):
    area=3.14*r**2
    print(f"Area of Circle with radius {r} is {area}")
#callimg the function
areaofcircle(10)
areaofcircle(27)