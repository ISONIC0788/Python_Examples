class Person:
    def __init__(self ,name  , age ):
        self.name = name 
        self.age = age 
    def greet(self):
        print("hello , my name is "+ self.name)
p1 = Person("Emil" , 25 )
p1.greet()


class Car:
    def __init__ (self , brand , model , year):
        self.brand = brand
        self.model = model
        self.year = year
    def display_info(self):
        print(f"{self.year}{self.model}{self.brand}")

car1 = Car("Toyota" , "Coralla" , 2020)

car1.display_info()


#calling other method usn self 

class Person2:
    def __init__(self , name ):
        self.name = name 
    def greet(self):
        return "hello "+ self.name 
    def welcome(self):
        message = self.greet()
        print (message + "! Welcome to our wesbsite ")
p1 = Person2("eebedi")
p1.welcome()


class Calculator:
    def add(self , a , b ):
        return a + b 
    def multiply(self , a , b ):
        return a * b 
calc = Calculator()

print(calc.add(23 , 45 ))
print(calc.add(4 , 7 ))

class Person3:
    def __init__(self , name , age ):
        self.name = name 
        self.age = age 
    def __str__(self):
        return f"{self.name}({self.age})"

p1 = Person3("Ebed" , 36)
print(p1)
print(p1.__str__)



class Playlist:
    def __init__(self , name ):

        self.name = name 
        self.songs = []
    def add_song(self , song ):

        self.songs.append(song)
        print(f"Added : {song}")

    def remove_song(self , song):

        if song in self.songs:
            self.songs.remove(song)
            print(f"Removed:{song}")
    def show_songs(self):
        print(f"Playlist '{self.name}':")
        for song in self.songs:
            print(f"- {song}")
my_playlist = Playlist("Favorites")
my_playlist.add_song("Bohemian Rhapsod")
my_playlist.add_song("Stairway to Heaven")
my_playlist.show_songs()
