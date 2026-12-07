class Myclass:
    x = 5
p1 = Myclass()

print(p1.x)


del p1 

if 'p1' not in locals() :
    print("delete succes full")
else: 
    print("failde ");


class Person:
    def __init__(self , name , age ):
        self.name = name 
        self.age = age 
p1 = Person("Emil" , 36)

print(p1.name)
print(p1.age)


#creation of class without __init__()

class Person1:
    pass
p1 = Person1()
p1.name  = "Tobias"
p1.age = 25 

print(p1.name)
print(p1.age)

#class with default values 

class Person2:
    def __init__(self , name , age=18):
        self.name = name 
        self.age = age 

p1 = Person2("Emil")
p2 = Person("Tobias" , 25 )


print(p1.name , p1.age)
print(p2.name , p2.age)