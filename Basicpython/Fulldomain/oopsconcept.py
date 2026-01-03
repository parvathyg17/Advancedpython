# class Employee():
#     company="google"
#     def __init__(self,emp_name,salary):
#         self.emp_name=emp_name
#         self.salary=salary
    
#     # instance method
#     def show(self):
#         print(f"employee: {self.emp_name} \n salary :{self.salary}\n company :{self.company}")

#     @classmethod
#     def change_comp(cls,company):
#         cls.company=company
#         print(cls.company)
    
#     #staticmethod
#     @staticmethod
#     def sal_inc(salary,inc):
#         new_salary=salary+inc
#         print(new_salary)
    
# emp=Employee("manu",1200)
# emp.show()
# emp.change_comp("myntra")
# emp.show()

# emp.sal_inc(emp.salary,1000)
# Employee.company="brototype"
# print(Employee.company)
# emp.show()
# print(emp.salary)

# # Class variable - total user count 

# # Every time a  new object creates an increment total user count

# # Create a function a class method to print total number of users
# # Create a static method called check_password to check the password length is greater than 6

# class User():
#     count=0
#     def __init__(self,name,passwd):
#         self.name=name
#         self.passwd=passwd
#         User.count +=1
    
#     def show(self):
#         print(self.name,self.passwd)


#     @classmethod
#     def total_user(cls):
#         print("total user",cls.count)
    
#     @staticmethod
#     def pass_check(pas):
#         if len(pas)>6:
#             print("valid")
#         else:
#             print("not")

# samp1=User("kukku","parvathi")
# samp1.show()
# samp2=User("kuk","pa")
# samp3=User("kuk","parvathi")
# samp2.pass_check(samp2.passwd)
# User.total_user()
# samp2.total_user()

# Task 1: Create a class called Employee with two attributes: name and salary. Use the __init__ method to initialize them.

class Employee():
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
    @property
    def salary(self):
        return self.__salary
    
    @salary.setter
    def salary(self,am):
        self.__salary=am
        
emp1=Employee("adhi",120000)
emp1.salary=2900
print(emp1.salary)

# //name mangling
print(emp1._Employee__salary)


class Animal():
    def sound(self):
        print("animal make sound")
class Cat(Animal):
    def sound(self):
        super().sound()
        print("cat makes sound")
class Dog(Animal):
    def sound(self):
        print("dog makes sound")


def common(obj):
    obj.sound()


c=Cat()
c.sound()
d=Dog()

common(d)


class Obj_Add():
    def __init__(self,num):
        self.num=num

    def __mul__(self,other):
        return self.num * other.num
    
n1=Obj_Add(10)
n2=Obj_Add(20)
n3=n1 * n2
print(n3)
    
from abc import ABC, abstractmethod


class Company(ABC):
    def __init__(self,c_name):
        self.c_name=c_name
    
    @abstractmethod
    def salary(self,n):
        pass

class Employee(Company):
    def __init__(self, emp_name,c_name):
        super().__init__(c_name)
        self.emp_name=emp_name

    def salary(self,am):
        print("company :",self.c_name)
        print("employee :",self.emp_name)
        print("salary :",am)
emp1=Employee("kukku","google")
emp1.salary(10000)


class Father:
    def skill(self):
        print("Driving")
        super().skill()

class Mother:
    def skill(self):
        print("Cooking")
        

class Child(Father, Mother):
    def skill(self):
        
        print("Drawing")
        super().skill()

c = Child()
c.skill()
print(Child.mro())


#single inheritence

class Vehicle():
    def __init__(self,name):
        self.name=name
        print(f"this is {name}")
    def gear(self):
        print("i have gear i am vehicle ")
class Car(Vehicle):
    def __init__(self,c_name,name):
        self.c_name=c_name
        print(f"i am {c_name}")
        super().__init__(name)
    def gear(self):
        super().gear()
        print(f"i have gear because i am {self.c_name}")

audi=Car("audi","car")
audi.gear()

#multilevel inheritence
# class Animal():
#     def sound(self):
#         print("animal maeks sound")
# class Dog(Animal):
#     def cute(self):
#         print("i am a cute dog")
# class Puppy(Dog):
#     def ne_born(self):
#         print("i am a newborn puppy")

# p=Puppy()
# p.ne_born()
# p.cute()
# p.sound()

#hierarichal inheritence
class Animal():
    def sound(self):
        print("animal maeks sound")
class Dog(Animal):
    def cute(self):
        print("i am a cute dog")
class Cat(Animal):
    def __init__(self):
        print("i am constructor")
    def sound(self):
        super().sound()
        print("i am a cute cat")
c=Cat()
c.sound()
#multiple inheritence

class A():
    def a_method(self):
        print("class A")

class B(A):
    def a_method(self):
        super().a_method()
        print("class B")

class C(A):
    def a_method(self):
        super().a_method()
        print("class c")
class D(B,C):
    def a_method(self):
        super().a_method()
        print("i am D")
d=D()

d.a_method()
print(D.mro())


from abc import ABC, abstractmethod
class Sample(ABC):
    def __init__(self):
        print("i am abstract method")

    @abstractmethod 
    def salary(self):
        pass
class Vals(Sample):
    def salary(self,n):
        print("amount is",n)
s=Vals()
s.salary(10)
