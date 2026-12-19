"""1. Инкапсуляция"""


class Person:
    def __init__(self, age):
        self.__age = age

    def set_age(self, age):
        self.__age = age
        if self.__age < 0:
            raise ValueError('Age cannot be negative')

    def get_age(self):
        return self.__age


p = Person(0)
p.set_age(25)
print(p.get_age())
p.set_age(-5)
print(p.get_age())

"""2. Наследование"""


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("I'm an animal!")


class Dog(Animal):
    def speak(self):
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"


dog = Dog("Muha")
cat = Cat("Tera")
print(dog.name, dog.speak())  # Вывод: Muha Woof*
print(cat.name, cat.speak())  # Вывод: Tera Meow*

"""3. Полиморфизм"""


class Vehicle:
    pass

    def move(self):
        print("Vehicle is moving")


class Car(Vehicle):

    def move(self):
        return "Car is driving"


class Bicycle(Vehicle):

    def move(self):
        return "Bicycle is pedaling"


car = Car()
bike = Bicycle()
# print(car.move()) # Вывод: Car is driving*
# print(bike.move()) # Вывод: Bicycle is pedaling*


"""4. Абстракция"""

from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2


rect = Rectangle(10, 5)
circle = Circle(7)
print(rect.area())  # Вывод: 55*
print(circle.area())  # Вывод: ~150*
