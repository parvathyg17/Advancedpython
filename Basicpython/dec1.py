#basic example
def outer(func):
    def inner(*args):
        print("start fn")
        result=func(*args)
        print("ended fn")
        return result
    return inner
@outer
def greet(name,age):
    print(f"Haiii!{name},{age}")
greet("mittu",10)

def log(func):
    def wrapper(*args):
        print(f"the {func.__name__} num is {args}")
        return func(*args)
    return wrapper
@log
def logging(a,b,c):
    print("logged successfully")
logging("chikku",10,12)

def userlog(func):
    def inner(user,*args):
        if user != "admin":
            print("access denied")
        else:
            return func(user,*args)
        
    return inner
@userlog
def auth(name):
    print("logged succesfully!!!!!!",name)

auth("admin")

import time
def timer(func):
    def inner(*args):
        start = time.time()
        result= func(*args)
        end=time.time()
        print(f"The {func.__name__} took {end - start:.2f} seconds")
        return result
    return inner
@timer
def process(n):
    time.sleep(n)
process(2)