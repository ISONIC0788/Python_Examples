child1 = {
    "name":"Emil",
    "year":"2004"
}

child2 = {
    "name":"Emil",
    "year":"2004"
}

child3 = {
    "name":"Emil",
    "year":"2004"
}

myfamily = {
    "child1":child1,
    "child2":child2,
    "child3":child2,
    
}


print(myfamily)


for x ,obj in myfamily.items():
    print(x)
    for y in obj:
        print(y + "" , obj[y])


# thisdict =	{
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }

# thisdict["year"] = 2018 
# x = thisdict.items() # added allow to update dictionary


# print (x)

# thisdict.update({"year":2020})
# y = thisdict.items()  # adde allow to update dictionary 
# print(y)

# thisdict["color"]="red"

# thisdict.update({"type":"vaautuer"})

# print(thisdict)


# # for x in thisdict:
# #     print(thisdict[x])

# for x in thisdict.keys():
#     print(x)

# for x in thisdict.values():
#     print(x)
# for x , y in thisdict.items():
#     print(x , y )


# mydict = thisdict.copy()

# print(mydict)

# mydict2 = dict(thisdict)

# print(mydict2)
# to remove items 

# thisdict.pop("color")

# print(thisdict)

# thisdict.popitem()

# print(thisdict)


# del thisdict["year"]

# print(thisdict)

# # del thisdict

# thisdict.clear()

# print(thisdict)

# x  = thisdict.items()
# print(x)

# thisdict["color"]= "red"

# print(x)

# if "model" in thisdict:
#     print("Yes, 'model' is one of the key in the this dict dictionary ")


# # x = thisdict["model"]
# x = thisdict.get("model")
# keys = thisdict.keys()
# print(x)
# print(keys)

# valuess = thisdict.values()

# print(valuess)

# # car["color"] = "red"

# print(x)




# thisdict = dict(name = "john" ,age = 36 , country = "Norway")

# print(thisdict)


# thisdict = {
#     "brand":"Ford",
#     "model":"Mustang",
#     "year": 1964
# }

# print(thisdict)

# print(thisdict["brand"])

# print(len(thisdict))

# print(type(thisdict))