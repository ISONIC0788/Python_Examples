a = 15 #this global variable 
def something():

    # print(globals()['a']) # now i can globle variable  

    globals()['a'] = 20 # here you are changin varaible to from 10 upto 20 

    a= 10
    print("inside: " , a )  # this local variable 

something()

print("out side varible:" , a)