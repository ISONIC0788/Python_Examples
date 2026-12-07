class Person:
    def __init__(self , fname , lname):
        self.firstname = fname
        self.lastname = lname
    def printname(self):
        print(self.firstname , self.lastname)

x = Person("John" , "Doe")

x.printname()


# creating of childe class 

class Student(Person):
    pass

x = Student("Mike" , "Olsen")

x.printname()

##

class Parent:
    #parent attribute and methods 
    pass

class child(Parent):
    #child attributes and methods 
    pass

class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    pass

dog = Dog()



dog.eat()


class Vehicle:
    def start(self):
        print("Vehicle is starting")
class Car(Vehicle):
     pass


car = Car()
car.start()



class Person












