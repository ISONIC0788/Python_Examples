# collection = single "variable " used to store multiple values
# list = [] ordered and changeable . duplicate OK 
# Set = {} unordered and immutable , but Add/remove ok . NO duplicate
#Tuple =() ordered and unchangeable . Duplcate OK .Faster

#==============LIST ======================================

# fruits = ["apple" , "orange" , "banana" , "coconut"]

# print(fruits[0])

# print(fruits[::3])#['apple', 'coconut']
# print(fruits[::1])#['apple', 'orange', 'banana', 'coconut']
# print(fruits[::-1]) #['coconut', 'banana', 'orange', 'apple']

# for fruit in fruits:
#     print(fruit, end="_")

# print(dir(fruits))

# print(len(fruits))
# print(help(fruits))

# print("apple" in fruits)

# fruits[0] = "pineapple"

# fruits.append("pineapple")
# fruits.remove("apple")

# fruits.insert(0 , "pineapple")

# fruits.sort()

# fruits.reverse()
# fruits.clear()
# print(fruits.index("apple"))

# print(fruits.count("banana"))

# print(fruits)
# for fruit in fruits:
#     print(fruit)


#==================SET=====================
# fruits = {"apple" , "orange" , "banana" , "coconut"} 
# fruits.add("PineApple")
# fruits.remove("apple")
# fruits.pop()# this it remove what ever element is first 

# fruits.clear()


# print(fruits)

#=============TUPLE ==============
fruits = ("apple" , "orange" , "banana" , "coconut" , "coconut")
print("pineapple" in fruits)
print(fruits.index("apple"))
print(fruits.count("coconut"))
for fruit in fruits:
    print(fruit)



