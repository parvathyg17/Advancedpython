# def greet(func):
#     return func("hello")

# def upper(text):
#     return text.upper()

# print(greet(upper))

# def n(na):
#     return na(5,10)


# def num(a,b):
#     return a+b

# print(n(num))



def greet(name):
    def inner():
        return f"hello,{name}"
    return inner

s=greet("kukku")
print(s())


def num(n):
    def inner():
        return n*n
    return inner 
sq=num(5)
print(sq())


def num(func,n):
    return func(n)

def sq(a):
    return a*a

print(num(sq,10))

