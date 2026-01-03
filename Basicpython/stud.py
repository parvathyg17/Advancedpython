# ages = {"Arun": 22, "Bala": 19, "Chitra": 25, "Devi": 20, "Esha": 23}
# # Total and Average Age
# a=[]
# total=sum(ages.values())
# print(total)
# for k,v in ages.items():
#     if v>20:
#         a.append((k,v))
# print(a)
# print(dict(a))
# n=len(ages)
# print(n)
# avg=total/n
# print(avg)

# a={}
# total=sum(ages.values())
# print(total)
# for k,v in ages.items():
#     if v>20:
#         a[k]=v
# print(a)


# #sort by age
# s={}
# for v in ages.values():
#     sorted(v)
#     s[k]=v
# print(s)


def myFun(x, y=0):
    print("x:", x)
    print("y:", y)

myFun(10)  # y will be 50
myFun(10, 20,)  # y will be 20


def welcome(name):
    """
    This function takes a name as input
    and prints a welcome message.
    """
    print("Hello,", name, "Welcome to PythonGeeks!")

print(welcome.__doc__)


def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(4))  # 24





def outer():
    x = "enclosing"
    
    def inner():
        
        print(x)
    
    inner()
    


outer()  # prints "local"

def outer():
    msg = "Hello"
    
    def inner():
        nonlocal msg
        msg = "Hi"
    
    inner()
    print(msg)

outer()  # prints Hi

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(10))  # Output: 55


