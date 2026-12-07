#input() = function that prompt the user to enter data 
# return the entered data as string 

name = input("What is your name?:")
age = int(input("How old are your?: "))

age = age + 1

print(f"Hello {name}!")
print("HAPPY BIRTHDAY!")
print(f"You are {age} years old")