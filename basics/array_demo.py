from array import *

arr1 = array('i',[33 ,4 , 55 , 5 ,66 ])
# arr2 = array(arr1.typecode, arr1.tolist())
arr2 = array(arr1.typecode, (n for n in arr1))

arr1[2] = 54 


# print(type(arr1))
# print(arr1.tolist())

# print (arr1.buffer_info())
# arr1.append(77)
# arr1.reverse()



# for n in arr1:
#     print(n)

print(arr1)
print(arr2)
