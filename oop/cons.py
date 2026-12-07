class Abc:
    def __new__(cls):
        print("constructor called")
        return super(Abc , cls).__new__(cls) #this allow to use init
        #this is consitructor 
    def __init__(self):
        print("init called")

    def show(self):
        print("in show")

obj1 = Abc()
obj1.show()

obj2 = Abc.__new__(Abc)
#let calle init 

obj2.__init__()

obj1.show()

