def log_deco(func):
    def wrap(*args, **kwargs ):
        print("values" ,args )
        result = func(*args)
        print("Result " , result)
        return result
    return wrap


def greater_first(func):
    def wrap(a , b ):
        if a < b :
            a, b  = b , a 
        return func(a , b )
    return wrap
@log_deco
@greater_first
def sub(a , b):
    # if a<b:
    #     a , b = b , a 
    return a - b 

@greater_first
def devide(a , b ):
    # if a < b :
    #     a, b = b ,a , b
    return a /b 
@log_deco
def add(a , b ):
    return a + b 



result1 = devide(8 , 20)
print(result1)


result = sub(2 , 4 )
print(result)


result3 = add(5 , 7 )

print(result3)
