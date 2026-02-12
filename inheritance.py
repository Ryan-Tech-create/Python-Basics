#super/parent class
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return f'Hey'
    def parentmethod(self):
        return 'From Parent method'

#child/sub class
class Dog(Animal):
    def childmethod(self):
        return f'From Child method'
    def speak(self):
        return f'Bark! Bark!'

#creating object
mydog = Dog("Hercules")
print(mydog.name)

#calling a method from super class
print(mydog.parentmethod())
#override the parent speak method
print(mydog.speak())
#calling a method in child class
print(mydog.childmethod())

#cat child class
class Cat(Animal):
    def speak(self):
        return f'Purrrr!'
    def childmethod(self):
        return f'From Child method'
#create object
mycat = Cat("Daisy")
print(mycat.name)
#override the parent speak method
print(mycat.speak())
#calling the method in child class
print(mycat.childmethod())