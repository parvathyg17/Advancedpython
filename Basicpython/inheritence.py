# # #single inheritence

# # class single:
# #     def __init__(self,a,b):
# #         self.a=a
# #         self.b=b
# #     def addsum(self):
# #         print(self.a + self.b)
# # class child(single):
# #     def __init__(self,name,a,b):
# #         super().__init__(a,b)
# #         self.name=name
# #     def child(self):
# #         print("my parent is single")
# # c=child("minnu",1,2)
# # c.addsum()

# # #multilevel inheritence

# # class single:
# #     def __init__(self,a,b):
# #         self.a=a
# #         self.b=b
# #     def addsum(self):
# #         print(self.a + self.b)
# # class child(single):
# #     def child(self):
# #         print("my parent is single")

# # class multi(child):
# #     def am(self):
# #         print("i am inherited from child my grandparent is single")

# # t=multi(2,4)
# # t.am()
# # t.addsum()
# # t.child()

# # #hieararichal inheritence


# # class single:
# #     def __init__(self,a,b):
# #         self.a=a
# #         self.b=b
# #     def addsum(self):
# #         print(self.a + self.b)
# # class child(single):
# #     def child(self):
# #         print("my parent is single")

# # class hiear(single):
# #     def am(self):
# #         print("i am inherited from child my grandparent is single")
# # h=hiear(10,5)
# # h.addsum()
# # print(multi.mro())


# # #multiple inheritence

# # class father:
# #     def parent(self):
# #         print("i am father")
# # class mother:
# #     def parent(self):
# #         print("i am mother")

# # class child(father,mother):
# #     def chi(self):
# #         print("i am child hehee")
# # c=child()
# # c.parent()

# # print(child.mro())

# # #diamond prblm
# # class A:
# #     def show(self):
# #         print("A")

# # class B(A):
# #     def show(self):
# #         print("B")
# #         super().show()

# # class C(A):
# #     def show(self):
# #         print("C")
# #         super().show()

# # class D(B, C):
# #     def show(self):
# #         print("D")
# #         super().show()

# # D().show()


# # #hybrid inheritence

# # class flowers:
# #     def smell(self):
# #         print("its flowers")
# # class perfumes(flowers):
# #     def smell(self):
# #         print("its perfumes")
# #         super().smell()
# # class scents(flowers):
# #     def smell(self):
# #         print("its scents")
# #         super().smell()
# # class buy(perfumes,scents):
# #     def smell(self):
# #         print("i am goin to buy")
# #         super().smell()
# # b=buy()

# # b.smell()
# # print(buy.mro())


# # #generator yield
# # def sqs():
# #     i=1
# #     while i < 10:
# #         sq=i*i
# #         yield sq
# #         i+=1
# # val=sqs()
# # print(val.__next__())
# # print(val.__next__())

    



# # # for i in val:
# # #     print(i)

# # #exception handling
# # try:
# #     a=int(input("enter a num"))
# #     b=int(input("enter a num"))
# #     div=a/b 
# # except Exception as e:
# #     print("Error",e)
# # else:
# #     print("res is",div)
# # finally:
# #     print("✅ Program completed (this runs always).")

# # # manually raising error
# # age = int(input("Enter your age: "))

# # if age < 18:
# #     raise ValueError("Age must be 18 or above!")
# # else:
# #     print("You are eligible.")


# # from abc import ABC,abstractmethod
# # class vehicle(ABC):
# #     def show(self):
# #         print(" i am vehicle")
# #     @abstractmethod
# #     def gear(self):
# #         pass
# # class car(vehicle):
# #     def gear(self):
# #         print("i have gear")


# # class A:
# #     def show():
# #         print("class A")
# # class B(A):
# #     def show():
# #         super()
# #         print("class B")
# # class C(A):
# #     def show():
# #         super()
# #         print("class C")
# # class D(B,C):
# #     def show():
# #         super()
# #         print("class D")

# # nums = [1, 2, 3, 4, 5]
# # ans=list(map(lambda x:x*x,nums))
# # print(ans)

# nums = [1, 2, 3, 4, 5, 6]
# even=list(filter(lambda x:x%2==0,nums))
# print(even)

# import time
# def timer(func):
#     def wrapper():
#         start=time.time()
#         func()
#         end=time.time()
#         return print(f"{end-start:.2f}sec")
#     return wrapper
# @timer
# def process():
#     time.sleep(2)

# process()

# def fun():
#     for i in range(1,6):
#         yield i
# for i in fun():
#     print(i)

# with open("xam.txt","w") as f:
#     for i in range(1,6):
#         f.write(str(i) + "\n")
# li=[1, -2, 3, -4, 5]
# ans=[x for x in li if x>0]
# print(ans)
# # You have a dictionary . Write code to remove the key with the lowest value.
# d = {'a': 10, 'b': 5, 'c': 20}
# ans=min(d,key=d.get)
# print(ans)
# del d[ans]
# print(d)

# # Write a lambda to square a number.

# # Write a lambda to add two numbers.

# # Write a lambda to check if a number is even.
# sq=lambda x:x*x
# print(sq(5))

# sum=lambda x, y:x+y
# print(sum(10,20))

# even=lambda x: x %2 == 0
# print(even(9))


# # Task 1: Create a class called Employee with two attributes: name and salary. Use the __init__ method to initialize them.

# class Employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.__salary=salary
#     @property
#     def salary(self):
#         return self.__salary
#     @salary.setter
#     def salary(self,am):
#         if am >0:
#             self.__salary=am
# s=Employee("arathy",2500)
# print(s.salary)
# s.salary=18000
# print(s.salary)

# li=[1, 2, 3, 4, 5]
# ans=list(map(lambda x:x*x ,li))
# print(ans)

# ans=list(filter(lambda x:x%2==0,li))
# print(ans)

# def counter(n):
#     for i in range(n):
#         yield(i)
# for i in counter(10):
#     print(i)

# def outer(func):
#     def inner(n):
#         print("before function")
#         func(n)
#         print("after function")
#     return inner

# @outer
# def say_hello(n):
#     print("hello",n)
# say_hello("kukku")


# # Create a file sample.txt and write "Hello World!" into it.

# # Read the content of the file and print it.

# # Use the with statement.

# with open("sample110.txt","w") as f:
#     f.write("hello world")
# with open("sample110.txt","r") as f:
#     print(f.read())

# try:
#     a=int(input("enter a num"))
#     b=int(input("enter a num"))
#     div=a/b
# except ZeroDivisionError:

#     print("o is not divisible")

# finally:
#     print("code succesfully")

#multiple inher
class A:
    def sound(self):
        print("class A")
class B:
    def sound(self):
        super().sound()
        print("class B")
class C(B,A):
    def sound(self):
        super().sound()
        print("class C")
c=C()

c.sound()
print(C.mro())

from abc import ABC ,abstractmethod
class Vehicle(ABC):
    def show(self):
        print('i am abc vehicle')
    
    @abstractmethod
    def gear(self):
        pass

class Car(Vehicle):
    def sound(self):
        print("ghrrr")
    def gear(self):
        print("i am car")

cs=Car()
cs.sound()
cs.gear()


class Animal:
    def sound(self):
        print("dhrr")
class Cat:
    def sound(self):
        print("meow")
class Dog:
    def sound(self):
        print("bow bow")

def common(name):
    name.sound()

Do=Dog()
Co=Cat()
common(Co)
common(Do)



class Bank:
    def __init__(self,name,amount):
        self.name=name
        self.__amount=amount
    @property
    def amount(self):
        return self.__amount
    @amount.setter
    def amount(self,am):
        if am >0:
            self.__amount=am
c1=Bank("parvathy",1200)
print(c1.amount)
c1.amount=29000
print(c1.amount)

print(c1._Bank__amount)