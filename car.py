#car= color,model,engine,make
class Car:
    def __init__(self,brand,color,engine):
        self.brand = brand
        self.color = color
        self.engine = engine
#returns a readable string when you print the object
    def __str__(self):
        return f'{self.brand} {self.color} {self.engine}'
    def display_info(self):
        return f"The Car Brand is a: {self.brand}, Color: {self.color}, Engine: {self.engine}"

#creating an object
car1 = Car("Mercedes Benz","Black",3000)
#another object
car2 = Car("Lamboghini","Navy Blue",10000)
#accessing the attributes
print(car1.brand)
print(car1.color)
print(car1.engine)
print(car2.brand)
print(car2.color)
print(car2.engine)
#accessing the display info
print(car1.display_info())
print(car2.display_info())
print(car2)
