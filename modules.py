#a module is a python file that can contain functions
#that we can re-use
#built-in modules
import math
import datetime
print(math.sqrt(100))
print(math.pi)
print(math.e)
print(math.pow(7,3))
print(math.sin(math.pi/2))
print(math.ceil(3.47))
import random
print(random.randint(1,100))
#todays date
print(datetime.datetime.now())
today=(datetime.datetime.now())
print(today.year)
print(today.month)
print(today.day)
print(today.hour)