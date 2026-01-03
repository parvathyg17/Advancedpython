# def printnum():
#     for i in range(1,11):
#         yield i
# for i in printnum():
#     print(i,end=" ")


def fib():
    a=0
    b=1
    while True:
        yield a
        a,b=b,a+b
f=fib()
for i in range(10):
    print(next(f))

def sq(n):
    return n*n
def num(fun,n):
    return fun(n)

print(num(sq,5))


try:
    f=open("d.txt","r")
    a=10
    b=0
    div=a/b
except FileNotFoundError:
    print("file not found")
except ZeroDivisionError:
    print("not divided by zero")
finally:
    print("code executed succesfully")

#gen
def num():
    for i in range(1,6):
        yield i

for i in num():
    print(i)

def fibo():
    a,b=0,1
    while True:
        yield a
        a,b=b,a+b

fi=fibo()
for i in range(10):
    print(next(fi))