#Type casting of converting   a variable from
# str() ,int() , float() , bool()

name = "Bro Code"
age = 25 
gpa = 3.2
is_student = True 

gpa = int(gpa)

print(gpa)

age = float(age)

print(age)


age = str(age)

age += "1"

print(age)

name = bool(name)

print(name)



print(type(age))
print(type(name))