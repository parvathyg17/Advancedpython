#single inher
class teacher:
    def __init__(self,tname,tage,tsub):
        self.tname=tname
        self.tage=tage
        self.tsub=tsub
    def teacher_det(self):
        print(f"Teacher  name is {self.tname}\nage :{self.tage} \nsubject:{self.tsub}")

class student(teacher):
    def __init__(self,name,age,divs,tname,tage,tsub):
        super().__init__(tname,tage,tsub)
        self.name=name
        self.age=age
        self.divs=divs
    def student_det(self):
        print(f"student name is{self.name}\nage :{self.age} \n class:{self.divs}")

minnu=student("Minnu",17,"10th","bhanu",40,"english")
print(minnu.tname)
minnu.teacher_det()

#multilevel in
class flowers:
    def feature(self):
        print("hii flowers")

class rose(flowers):
    def ros(self):
        print("hiii i am rose ")
class color(rose):
    def col(self):
        print("hii iam rose color red")
c=color()
c.feature()
c.ros()
c.col()

#hierarichal inclass flowers:
class flowers:
    def feature(self):
        print("hii flowers")

class rose(flowers):
    def ros(self):
        print("hiii i am rose ")
class lilly(flowers):
    def col(self):
        print("hii iam lilly")
c=lilly()
c.feature()
c.col()

r=rose()
r.feature()
r.ros()

#multiple inh

class A:
    def show(self):
        print("i am class A")
class B(A):
    def show(self):
        
        print("i am class b")
        super().show()
class C(A):
    def show(self):
        print("i am class c")
class D(B,C):
    def show(self):
        print(" i am class D")
        super().show()
ans=D()
ans.show()
print(D.mro())

#hybrid inh
class A:
    def show1(self):
        print("i am class A")
class B(A):
    def show2(self):
        
        print("i am class b")
        
class C(A):
    def show3(self):
        print("i am class c")
class D(B,C):
    def show4(self):
        print(" i am class D")

ans=D()
ans.show1()
ans.show2()
ans.show3()
ans.show4()        


#methos overloading

class val:
    def add(self,a,b,c=0,d=0):
        return a+b+c+d
s=val()
print(s.add(10,20,10))

#method ovrerriding

class Animal:
    def show(self):
        print("i am animal class")

class Dog(Animal):
    def show(self):
        print("i am Dog class")

c=Dog()
c.show()

#operator overloaing
class nums:
    def __init__(self,a):
        self.a=a 
    def __add__(self,other):
        return nums(self.a + other.a)
s1=nums(10)
s2=nums(20)
s3=s1+s2
print(s3.a)

