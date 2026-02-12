#class- a blueprint for creating
#object- an instance of a class
#object:- attributes,methods
#Student(attributes):- name,age,course
#method- what it can do
class Student:
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course

    def __str__(self):
        return f'Name is {self.name} age:{self.age} course:{self.course}'
    def getemail(self):
        return f'{self.name}@emobilis.co.ke'

#a method that displays student name and course
    def display_info(self):
        return f'Student is {self.name} and is learning {self.course}'

#creating an object
# [FORMAT]--> objectname=classname(values)
stud1 = Student("Ryan", 18, "Python")
print(stud1.name)
print(stud1.age)
print(stud1.course)

#creating another object
stud2 = Student("Bryson", 22, "CyberSecurity")
#accessing the values
print(stud2.name)
print(stud2.age)
print(stud2.course)

print(stud1)
print(stud2)

stud3 = Student("Jayden", 20, "MIT")
print(stud3)

#accesing the values
print(stud1.name)
print(stud2.age)

#calling the getemail
print(stud2.getemail())

#calling the display_info()
print(stud1.display_info())
print(stud2.display_info())
print(stud3.display_info())