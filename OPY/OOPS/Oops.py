# Object Oriented Programming in Python
# 1. Class
# 2. Object
# 3. Inheritance
# 4. Polymorphism
# 5. Encapsulation
# 6. Abstraction

# Class is a blueprint for creating objects
# Object is a real world entity

# Class is a template for creating objects
# Object is a real world entity


class Car:
    def __init__(self, name, model, color):
        self.name = name
        self.model = model
        self.color = color


BMW = Car("BMW", "X5", "Black")
print(BMW.name)
print(BMW.model)
print(BMW.color)