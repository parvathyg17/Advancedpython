#basic
class student:
    school_name="ABC SCHOOL"
    countobj=0
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark
        student.countobj+=1
    @classmethod
    def obj_count(cls):
        print("count of obj is:",cls.countobj)
    @classmethod
    def change_school_name(cls):
        cls.school_name="TECHO HUB"
    def show_stud(self):
        print(f"student details: {self.name} and marks {self.mark}")
    @staticmethod
    def mark_perform(num):
        if num>50:
            print("excellent")
        else:
            print("need to improve")

riya=student("Riya",88)
asina=student("Riya",88)
rlla=student("Riya",88)
alla=student("Riya",88)
riya.mark_perform(88)
riya.show_stud()
riya.change_school_name()
print(riya.school_name)
student.obj_count()

#ducktyping

class Dog:
    def sound(self):
        print("bow bow")
class cat:
    def sound(self):
        print("meow")
def common(sme:any):
    sme.sound()
d=Dog()
c=cat()
common(d)
common(c)


#encapsulation

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
    def get_salary(self):
        return self.__salary
    def set_salary(self,am):
        if am >1000:
            self.__salary = am
    
c=Employee("priya",2500)
c.set_salary(50000)
print(c.get_salary())


# print(c.__salary)


#abstraction
from abc import ABC,abstractmethod
class Animal(ABC):
    def show(self):
        print("i am animal class")
    @abstractmethod
    def sound(self):
        pass
class dog(Animal):
    def dis(self):
        print("i am dog")
    def sound(self):
        print("bow bow")
class cat(Animal):
    def ca(self):
        print("i am cat")
    def sound(self):
        print("meow")
c=cat()
d=dog()
c.sound()
d.sound()

