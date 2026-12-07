
# def add(num1 , num2 , num3 , num4 ):
#     return num1 + num2


# def add(num1 , *num2):  # variable length argument
#     sum = num1
#     for n in num2:
#         sum +=n
#     # print(num1)
#     # print(num2)
#     # 4
#     # (5, 6, 7)
#     return sum 


# result = add(4, 5 , 6 , 7)

# print(result)


# def person(name , age):
#     print("name:" , name)
#     print("age:"  , age )
# person(age = 30 , name = "Navin "  ) #key wrd argument 


def person(name , **kwlargs):
    print("name:" , name)
    for k,v in kwlargs.items():
        print(k,":",v)
person( name = "Navin " , age=30 , loc="Pune"  , tech="Python"  ) 