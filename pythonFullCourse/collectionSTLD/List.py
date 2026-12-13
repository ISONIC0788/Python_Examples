
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

newlist = [x for x in fruits if "n" in x]

print(newlist)

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]

thislist.sort()

print(thislist)

thislist.sort(reverse=True)

print(thislist)

thislist.reverse()

print(thislist)

mylist = thislist.copy()

print (mylist)

list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

list2.extend(list1)
print(list2)

list3 = list1 + list2

print(list3)

# thislist = ["apple", "banana", "cherry"]

# for x in thislist:
#     print(x)


# for i in range(len(thislist)):
#     print(thislist[i])


# i = 0
# while i < len(thislist):
#     print(thislist[i])
#     i = i+ 1 


# #short form 
# print("Hy men")
# [print(x) for x in thislist]













# REMOVE AND ADD LIST =========================

# thislist = ["apple", "banana", "cherry"]
# tropical = ["mango", "pineapple", "papaya"]
# thistuple = ("kiwi" , "orange")

# thislist.append("orange")

# thislist.insert(1,"straw berry")

# print(thislist)

# thislist.extend(tropical)
# thislist.extend(thistuple)

# print(thislist)

# thislist.remove("banana")

# print(thislist)

# thislist.pop(3)

# print(thislist)

# del thislist[0]

# print(thislist)



# del   it delete list complete 
# clear is clear all value remain list empty 






# thislist = ["apple", "banana", "cherry"]


# thislist[1]= "blackcurrant"

# print(thislist)

# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]

# thislist[1:3] = ["blackcurrant", "watermelon"]

# thislist.insert(1,"watermelon")  #allow to insert new item without replacing exsting one 

# print(thislist)




# # print(thislist[1])

# # print(thislist[-1])

# # thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# # print(thislist[2:5])

# # print(thislist[:4])


# # print(thislist[2:])

# # if "apple" in thislist:
# #     print("Apple is exist")
# # else:
# #     print("it doesnt exist")






# # # print(type(thislist))
# # print(thislist)
# # print(len(thislist))
# # list1 = ["apple", "banana", "cherry"]
# # list2 = [1, 5, 7, 9, 3]
# # list3 = [True, False, False]
# # list4 = ["abc", 34, True, 40, "male"]

# # print(type(list4))


# # thislist2 = list(("apple" , "banana" , "cherry"))
# # print(thislist2)