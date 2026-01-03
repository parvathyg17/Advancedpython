# # # class employee:
# # #     company="brototype"
# # #     location="kochi"

# # #     def __init__(self,empid,empname,salary):
# # #         self.empid=empid
# # #         self.empname=empname
# # #         self.salary=salary

# # #     def display(self):
# # #         print(self.empname,self.empid,self.salary,self.company)

# # #     @classmethod
# # #     def change_company(self,nw):
# # #         self.company=nw


# # # obj1=employee(101,"Rahul",25000)
# # # obj2=employee(201,"leena",3000)

# # # obj1.display()
# # # obj2.display()
# # # obj1.change_company("pakapeer")
# # # obj1.display()
# # # print(employee.company)



# # class Student:
# #     school="Abcd ghss"

# #     def __init__(self,rollno,name,std,teacher):
# #         self.rollno=rollno
# #         self.name=name
# #         self.std=std
# #         self.teacher=teacher
# #     def stud_marks(self,eng,hindi,malayalam,science):
# #         self.eng=eng
# #         self.hindi=hindi
# #         self.malayalam=malayalam
# #         self.science=science
# #         print(f"english {self.eng},hindi {self.hindi},malayalam {self.malayalam},science {self.science}")
# #     def stud_avg(self):
# #         print(self.eng + self.hindi+self.malayalam + self.science/4)
# #     def display_student_details(self):
# #         print(f"school name:{Student.school}\n student name:{self.name}\n rollno {self.rollno}\n class: {self.std}\n Teacher name: {self.teacher} ")
# #     def student_marks(self):
# #         print(f"{self.name},{self.eng}")

# #     @classmethod
# #     def cls_methods(cls):
# #         print(f"class method is: {cls.school}")

# #     @staticmethod
# #     def slogan():
# #         n=121
# #         print("we are unique",n)




    
# # obj1=Student(101,"Parvathi","10th","Dhanya")
# # obj1.display_student_details()
# # obj1.stud_marks(100,99,90,89)
# # obj1.stud_avg()
# # obj1.display_student_details()
# # obj1.student_marks()
# # obj1.cls_methods()
# # Student.slogan()






# stu = [
#     {
#         "id": 1,
#         "name": "Alice",
#         "age": 20,
#         "math": 95
#     },
#     {
#         "id": 2,
#         "name": "Bob",
#         "age": 21,
#         "math": 85
#     },
#     {
#         "id": 3,
#         "name": "Charlie",
#         "age": 19,
#         "math": 88
#     }
# ]
# def details(students):
#     for s in students:
#         for k,v in s.items():
#             if k == "math" and v>=90:
#                 return s["id"]
# print(details(stu))



# grade = {
#     "Asha": 88,
#     "Ravi": 72,
#     "Meena": 95,
#     "John": 59,
#     "Kiran": 43
# }
# pas=0
# fail=0
# highest_mark=max(grade.items())
# print(highest_mark)
# for k,v in grade.items():
    
#     if v >=60:
#         pas+=1
#     else:
#         fail+=1
# print("passed count",pas)
# print("failed count",fail)
# def dgrad(mar):
    
#     for k,v in mar.items():
        
#         if v >= 90 and v <=100:
#             g="A"
#         elif v>=80 and v <=99:
#             g="B"
#         elif v>=70 and v <=89:
#             g="c"
#         elif v>=50 and v <=69:
#             g="D"
#         elif v >=0 and v <=49:
#             g="fail"
            
#         else:
#             print("default")
#         print(f"{k}-->{g}")
        
# dgrad(grade)

# ma=0
# topper=" "
# for k,v in grade.items():
#     if v > ma:
#         ma=v
#         topper=k
# print(topper,ma)

# mi=1000
# looser=" "
# for k,v in grade.items():
#     if v < mi:
#         mi=v
#         looser=k
# print(looser,mi)

# def avg(mar):

#     total=0
#     for k,v in mar.items():
#         total+=v
#     av=total/len(mar)
#     print(total)
#     print(av)
# avg(grade)
        

# //innerclass
# class college:
#     def __init__(self,clgname,deptname):
#         self.clgname=clgname
#         self.dp=self.dept(deptname)
#     class dept:
#         def __init__(self,deptname):
#             self.deptname=deptname
    
#     def display(self):
#         print(f"{self.clgname} {self.dp.deptname}")

# s1=college("abc college","computer sciene")
# s1.display()


#inheritence

class vehicle:
    def __init__(self,vname,loc,color):
        self.vname=vname
        self.loc=loc
        self.color=color
                 
        
    def withgear(self):
        print(f"the{self.vname} has gear")
    def nogear(self):
        print("no gear")


class audi(vehicle):
    def __init__(self,vname,loc,color):
        super().__init__(vname,loc,color)
        print("hey")
    def owner(self):
        
        print("its my car",self.color)


s=audi("audi","aud","red")

s.owner()
s.nogear()

#single inheritence  with method overriding
class parent:
    def __init__(self,namep,doing):
        self.namep=namep
        self.doing=doing
    def display(self):
        print(f"hii i am a {self.namep}  {self.doing}")

class child(parent):
    def __init__(self,cname,myclass,namep,doing):
        super().__init__(namep,doing)
        self.cname=cname
        self.myclass=myclass
    def display(self):
        super().display()
        print("all details")
        print(f"my name is {self.cname} and my parent name is {self.namep} {self.doing} and i am in {self.myclass} std")

s=child("tittu","10th","maya","she is a teacher")
s.display()

#method overloading
class over:
    def greet(self,name=None):
        if name is not None:
            print(name)
        else:

            print("hello i am from greet")
  
p=over()
p.greet("heheee")

#method overloading in class

class Demo:
    def add(self, *args):
        print(args)

obj = Demo()
obj.add(10, 20)
obj.add(5, 10, 15)
obj.add(1)
class Demo:
    def add(self, a=0, b=0, c=0):
        print(a + b + c)

obj = Demo()
obj.add(10, 20)       # uses 2 arguments
obj.add(5, 10, 15)    # uses 3 arguments
obj.add(7)            # uses 1 argument

#duck typing
class flowers:
    def smell(self):
        print("nice smell flowers")

class perfumes:
    def smell(self):

        print("nice smell perfumes")

class common:
    def cmn(self,sme:any):
        sme.smell()



lilly=flowers()
aud=perfumes()
s=common()
s.cmn(lilly)
s.cmn(aud)



#operator overloading

class sub:
    def __init__(self,a):
        self.a=a
       
    def __add__(self,other):
        print(self.a+other.a)
    def __sub__(self,other):
        print(self.a - other.a)
c1=sub(10)
c2=sub(20)
c3=c1+c2
c4=c1-c2


#abstraction 
from abc import ABC, abstractmethod
class parent(ABC):
    def hai(self):
        print("haiii")
    def forabs(self):
        pass

class child(parent):
    def ch(self):
            print("i am child")
    def forabs(self):
            print("i am child 1")
    
class child2(parent):
    def ch2(self):
            print("i am child2")
    
    def forabs(self):
        print("i am 2nd child ")

s=child2()
s.hai()
s.forabs()
t=child()
t.forabs()


#access modifiers and encapsulation

class product:
    def __init__(self):
        self.name="laptop"
        self._waranty=1
        self.__price=50000
    def show(self):
        print(self.name,self._waranty,self.__price)

s=product()
print(s.name)
print(s._waranty)
s.name="smart watch"
print(s.name)
s.show()


class Product:
    def __init__(self):
        self.name="nandhu"
        self.__price = 50000  # private

    def get_price(self):      # public getter
        return self.__price


class Electronics(Product):
    def show_price(self):
        print("Price from subclass:", self.name,self.get_price())


e = Electronics()
e.show_price()

#using property

class employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
    @property
    def gsalary(self):
            print( self.__salary)
    @gsalary.setter  
    def gsalary(self,amount):
            self.__salary=amount
            
em=employee("asha",2000)

em.gsalary
em.gsalary=800
em.gsalary



#using getter setter
# class employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.__salary=salary

#     def get_salary(self):
#             print( self.__salary)
        
#     def set_salary(self,amount):
#             self.__salary=amount
            
# em=employee("asha",2000)

# em.get_salary()
# em.set_salary(1600)
# em.get_salary()

#decorater

def myself(func):
    def modify(a,b):
        print("i am going to calculate")
        res=func(a,b)
        print("i calculated")
        return res
    return modify

@myself
def addsum(a,b):
  
    print( a+b)
addsum(10,20)




def mod(func):
    def inner(a):
        s=[]
        for i in a:
            s.append(i**2)
        return func(s)
    return inner

@mod
def lis(a):
    print(a)

lis([1,2,3,4,5,6])

def decorater(func):
    def wrapper():
        for i in range(3):
            func()
    return wrapper
    

@decorater
def sayhi():
    print("hii")

sayhi()


def upp(func):
    def wrapper():
       p= func().upper()
       return p
    return wrapper
    

@upp
def text():
    s="malayalam"
    return s

print(text())


def convlis(func):
    def wrapper(*args):
        s=list(args)
        return s
    return wrapper

@convlis
def nums(*a):
    print(a)

print(nums(1,2,3,4,5,6,5,2))

cls = [
    {"name": "sudheesh", "mark": 60, "grade": "B"},
    {"name": "hari", "mark": 50, "grade": "C"},
    {"name": "ajo", "mark": 70, "grade": "A"},
    {"name": "vinayak", "mark": 40, "grade": "E"}
]
s=list(map(lambda x:x["name"],cls))
print(s)


mar=list(map(lambda x:{"name": x["name"], "mark":x["mark"] + 10},cls))
print(mar)

pas=list(map(lambda x: x["name"],filter(lambda x: x["mark"]>=50,cls)))
print(pas)

gd=list(map(lambda x: {x["grade"], x["name"] },cls))
print(gd)