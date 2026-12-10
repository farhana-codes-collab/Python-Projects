#  In polymorphism, Two methods overriding and overloading. python doesnt persue overloading method, because its interpretated language, 

#  Q. Animal Sound System using Python Polymorphism OOPs , Overriding Method
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound (self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cats meow")

class Goat(Animal):
    def sound(self):
        print("Goat Baaaa")

dog = Dog()
cat =  Cat()
goat = Goat()


dog.sound()
cat.sound()
goat.sound()






