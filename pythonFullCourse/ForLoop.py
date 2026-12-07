#for loops = execute block  of  code fixed number 

# for counter in reversed(range(1 , 11)):
#     print(counter)
# print("HAPPY NEW YEAR!")

# for  x in range(1 , 11 , 3):
#     print(x)

# credit_card = "1234-5678-9012-3456"

# for x in credit_card:
#     print (x)

for x in range(1 , 21):
    if x == 13:
        # continue # this i will skip the 13
        break #this will terminate the loop
    else:
        print(x)