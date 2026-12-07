# fruits =     ["apple" , "orange" , "banana" , "coconut"]
# vegetables = ["celery" , "carrots" ,"patotoes"]
# meats =      ["chicken" , "fish" , "turkey"]

# groceries = [fruits , vegetables ,meats]

# fruits[0]="pineapple"

# groceries = [["apple" , "orange" , "banana" , "coconut"],
#              ["celery" , "carrots" ,"patotoes"] ,
#              ["chicken" , "fish" , "turkey"]]

# # print(groceries) [['apple', 'orange', 'banana', 'coconut'], ['celery', 'carrots', 'patotoes'], ['chicken', 'fish', 'turkey']]
# # print(groceries[0]) # ['apple', 'orange', 'banana', 'coconut']
# print(groceries[0][0])

# for collection in groceries:
#     # print(collection)
#     for food in collection:
#         print(food , end=" ")
#     print()


num_pad = ((1 , 2, 3 ),
           (4 , 5, 6),
           (7, 8 , 9) ,
           ("*", 0 , "#"))
#2d collection is collection made up to other collection 

for numbers in num_pad:
    # print(numbers)
    for num in numbers:
        print(num , end=" ")
    print()