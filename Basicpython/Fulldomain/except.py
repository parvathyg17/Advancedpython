class MyError(Exception):
    pass



def check_integer(func):
    def wrapper(a,b):
        if not isinstance(a,int) and isinstance(b,int):
                            raise MyError("must be integer")
        return func(a,b)
    return wrapper
@check_integer
def add(a, b):
    return a + b

print(add(10,20))




def divs(a,b):
    try:
        s=a/b
        return s
    except Exception as e:
        return e
    finally:
        print("code executed succesfully")




print(divs(10, 0))

def divs(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: division by zero is not allowed"
    finally:
        print("code executed successfully")


