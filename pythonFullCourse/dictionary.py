#dictionary = a collection of {key:values} pairs
#ordered and changeable . No duplicate 
capitals = {"USA":"Washington D.C.",
            "India":"New Delhi",
            "China":"Beijing",
            "Russia":"Moscow"}

# print(dir(capitals))

# print(capitals.get("japan"))

# if capitals.get("Russia"):

#     print("The capital exists")
# else:
#     print("The capital doesn't exist")

# capitals.update({"Germany":"Berlin"}) # you can insert new key value or update exsting 

# capitals.update({"USA":"Detroid"})


# capitals.pop("China")

#capitals.popitem()# it remove latest 

# capitals.clear()# use to clear the disctiony 

keys = capitals.keys()

# print(keys)

# for key in capitals.keys():
#     print(key)

# values = capitals.values()
# print(values)

# for value in capitals.values():
#     print(value)

# items = capitals.items()
# print(items)

for key , value in capitals.items():
    print(f"{key}:{value}")
