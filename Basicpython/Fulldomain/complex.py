def numbers():
    yield 1
    yield 2
    yield 3
gen=numbers()
for i in numbers():
    print(i)

#gen to print num from 1 t0 n
def num_info(n):
    for i in range(n+1):
        yield(i)
gen=num_info(5)
print(next(gen))
print(next(gen))
for i in gen:
    print(i)

#Generator to generate even numbers
def even_num(n):
    for i in range(1,n+1):
        if i%2==0:
            yield i
for i in even_num(10):
    print(i)

# Generator to generate Fibonacci series
def fibo(n):
    a=0
    b=1
    for i in range(n):
        yield a
        a,b=b,a+b
for i in fibo(10):
    print(i)


#Decorator to print before and after function execution

def outer(func):
    def inner():
        print("before func")
        func()
        print("after func")
    return inner
@outer
def greet():
    print("hello")

greet()

def outer(func):
    def inner(n):
        s=func(n*n)
        return s
    return inner



@outer
def num(a):
    return a
print(num(5))
import time
def outer(func):
    def inner(n):
        start=time.time()
        func(n)
        end=time.time()
        s=end-start
        print("time is",s)
    return inner


@outer
def task(n):
    for i in range(n):
        print("completed")
task(5)

def outer(func):
    def inner(n):
        if isinstance(n,int):
            return func(n)
        else:
            return "error"
    return inner
@outer
def num(n):
    return n
print(num(10))


# Recursive function to print numbers 1 to N
def num_show(n):
    if n==0:
        return
    num_show(n-1)
    print(n)
num_show(10)

# Factorial using recursion
def fact(n):
    if n==1:
        return 1
    return n* fact(n-1)
print(fact(5))

def fib(n):
    if n <=1:
        return n
    return fib(n-1) + fib(n-2)
for i in range(10):
    print(fib(i))