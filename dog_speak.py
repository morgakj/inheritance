"""
📝 Task 2: Method Overriding

Create a class Animal with a method speak() that just returns "Some sound".

Create two child classes:

Dog → override speak() to return "Bark!"

Cat → override speak() to return "Meow!"

Create objects of both Dog and Cat and call speak() on them.
"""
class Animal:
    def speak(self):
        return "make some pleasant noise"
class Dog(Animal):
    def speak(self):
        return "bark"
class Cat(Animal):
    def speak(self):
        return "Meow"
cat1 =Cat()
dog1 =Dog()
print(cat1.speak())
print(dog1.speak())