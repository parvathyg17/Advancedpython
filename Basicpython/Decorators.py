# def log_decorator(func):
#     def wrapper(*args, **kwargs):
#         print(f"Calling {func.__name__} with {args} and {kwargs}")
#         return func(*args, **kwargs)
#     return wrapper

# @log_decorator
# def add(a, b):
#     return a + b

# print(add(2, 3))


# def authenticated(user_role):
#     def decorator(func):
#         def wrapper(*args, **kwargs):
#             if user_role != "admin":
#                 print("Access Denied!")
#                 return None
#             return func(*args, **kwargs)
#         return wrapper
#     return decorator

# @authenticated("user")
# def delete_user(user_id):
#     print(f"User {user_id} deleted!")

# delete_user("user")  # Access Denied!


# def say_hello(func):
#     def wrapper():
#         print("function started")
#         func()
#         print("function ended")
#     return wrapper
# count=0
# def called(func):
    
#     def inner():
#         global count
#         count+=1
#         print(f"{count}")
#         return func()
#     return inner

# @called
# def greet():
#     print("hello")

# greet()
# greet()
# greet()
# greet()

# # def require_login(func):
# #     def inner(user):
# #         if not user.get("logged_in"):
# #             print("Access denied!")
# #             return
# #         return func(user)
# #     return inner

# # @require_login
# # def dashboard(user):
# #     print("Welcome to your dashboard!")

# # user1 = {"name": "Ali", "logged_in": False}
# # user2 = {"name": "Sara", "logged_in": True}

# # dashboard(user1)
# # dashboard(user2)

# # def userlog(func):
# #     def wrapper(user):
# #         if not user.get("loged in"):
# #             print("access denied")
# #             return
# #         return func(user)
# #     return wrapper


# def code(func):
#         def inner(user):

#             if not user["logged_in"]:
#                 print("Access denied!")
#                 return
#             return func(user)
#         return inner

# @code
# def dashboard(user):
#     print("Welcome to your dashboard!")

# user1={"logged_in":True}
# dashboard(user1)




# # Class variable - total user count 

# # Every time a  new object creates an increment total user count

# # Create a function a class method to print total number of users
# # Create a static method called check_password to check the password length is greater than 6


# class user:
#     total_user=0
#     def __init__(self,name,password):
#         self.name=name
#         self.password=password
#         user.total_user+=1
#     @classmethod
#     def totuser(cls):
#         print("total count of user:",cls.total_user)
#     @staticmethod
#     def checkpas(s):
#         if len(s)>6:
#             print("sucess")
#         else:
#             print("invalid")
# c1=user("parvathi","kukku")
# c2=user("riya","lekshmiriya")
# user.totuser()
# user.checkpas("lekshmiriya")


# # Create a Student class:

# # Add a class variable school_name.

# # Add instance variables name, grade.

# # Add an instance method to show student details.

# # Add a class method to change school name.

# # Add a static method to check if a grade is valid (between 1–12).

# class student:
#     school_name="Abc techo"
#     def __init__(self,name,grade):
#         self.name=name
#         self.grade=grade

#     def stud_details(self):
#         print(f"{self.name} and {self.grade}")
#     @classmethod
#     def change_sch_name(cls):
#         cls.school_name="little garden"
#         print(cls.school_name)
#     @staticmethod
#     def gradeis_valid(a):
#         if 1 <= a <=12:
#             print("valid")
#         else:
#             print("not")
# st=student("parvathi",10)
# st.gradeis_valid(10)
# st.change_sch_name()


# #generators
# #even no
# def even(n):
#     for i in range(1,n):
#         if i % 2 ==0:
#             yield i

# for i in even(10):
#     print(i)

# def sq(n):
#     for i in range(1,n):
#         yield i*i

# for i in sq(10):
#     print(i)


# def pos(a:list):
#     for i in a:
#         yield i

# for i in pos([1,2,3,4,5,6,7,8]):
#     print(i)

 
# print("...........................")
# def fib(n):
#     a,b=0,1
#     for i in range(n):
#         yield a
#         a,b = b, a+b
# for i in fib(10):
#     print(i)



# def odd(n):
#     for i in range(1,n+1):
#         if i %  2 != 0:
#             yield i

# for i in odd(10):
#     print(i)

# from functools import reduce

# # # List to use
# # data = [5, 15, 20, 25, 30, 35]

# # # Tasks
# # # a) Use filter() to select numbers greater than 20
# # # b) Use map() to multiply the filtered numbers by 2
# # # c) Use reduce() to find the sum of the final mapped list

# data = [5, 15, 20, 25, 30, 35]
# ans=reduce(lambda x,y:x + y,map(lambda x:x*2,filter(lambda x:x>20,data)))
# print(ans)


# # 🧠 Basic Lambda Questions

# # Write a lambda function to add 10 to a given number.
# # Example: input → 5, output → 15

# num=5
# ans= lambda x:x+10
# print(ans(num))

# # Write a lambda function to check if a number is even or odd.
# num=7
# ans=lambda x: "even" if x%2 == 0 else "odd"
# print(ans(num))

# # Write a lambda function to find the square of a number.
# num=5
# sq=lambda x:x*x
# print(sq(num))

# # Write a lambda function to return the maximum of two numbers.
# a=100
# b=20000
# maxi=lambda x,y:x if x>y else y
# print("max num is",maxi(a,b))

# # Write a lambda function to get the length of a string.
# st="malayalam"
# le=lambda x:len(x)
# print(le(st))

# # Write a lambda function to check if a string starts with the letter ‘A’.
# st="Apple"
# ans=lambda x:x.startswith("A")
# print(ans(st))

# # Write a lambda function to multiply three numbers.
# a,b,c=10,20,30
# ans=lambda x,y,z:(x*y*z)
# print(ans(a,b,c))

# # Write a lambda function to reverse a string.
# str="littu"
# ans=lambda x:x[::-1]
# print(ans(str))

# # Write a lambda function to find if a number is positive, negative, or zero (use conditional expression).
# n = lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
# print(n(5))   
# print(n(-3))  
# print(n(0))

# with open("demo10.txt","a") as fi:
#     fi.write("\nhaiiiiiiii its me")
# with open("demo10.txt","a") as fi:
#     fi.write("haiiiiiiii its me")

# with open("demo10.txt","a") as fi:
#     fi.write("haiiiiiiii its me")
# with open("demo10.txt","a") as fi:
#     fi.write("haiiiiiiii its me")
# with open("demo10.txt","a") as fi:
#     fi.write("haiiiiiiii its me")
# with open("demo10.txt","a") as fi:
#     fi.write("\nhaiiiiiiii its me")
# with open("demo10.txt","a") as fi:
#     fi.write("\nhaiiiiiiii its me")
# with open("demo10.txt","a") as fi:
#     fi.write("\nhaiiiiiiii its me")

# with open("demo10.txt","r") as fi:
#     for line in fi:
#         print(line)

# def coun():
#     count=0
#     def inner():
#         nonlocal count
#         count+=1
#         return count
#     return inner
# counter=coun()
# print(counter())
# print(counter())
# print(counter())
# print(counter())
# def decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Before function")
#         result = func(*args, **kwargs)
#         print("After function")
#         return result
#     return wrapper

# @decorator
# def add(a, b,c):
#     return a ,b, c

# print(add(5, 3,s=10))

# def log(func):
#     def wrapper(*args, **kwargs):
#         print(f"Calling function '{func.__name__}' with arguments {args} {kwargs}")
#         result = func(*args, **kwargs)
#         print(f"Function '{func.__name__}' returned {result}")
#         return result
#     return wrapper

# @log
# def add(a, b):
#     return a + b

# # Example usage
# add(5, 7)



def outer(func):
    def inner(*args, **kwargs):
        print("going to execute")  # before function
        result = func(*args, **kwargs)  # call the function
        return result  # print function's return in the middle
        print("end the process")  # after function
    return inner

@outer
def greet(n):
    return f"hello {n}"

# Call the function
greet("minnu")

def say_hello(func):
    def wrapper():
        print("function started")
        func()
        print("function ended")
    return wrapper
@say_hello
def greet():
    print("riya")
greet()




def decorator(func):
    def wrapper(*args):
        print("Before the function")
        result = func(*args)
        print("After the function")
        return result
    return wrapper

@decorator
def greet(name,a):
    return f"Hello, {name}{a}!"

print(greet("Alice",10))

# Output:
# Before the function
# Hello, Alice!
# After the function
