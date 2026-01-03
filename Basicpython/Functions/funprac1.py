# def greet(**name):
#     print(f"{name}")
#     for i,v in name.items():
#         print(v)
        


# greet(fruits="apple",num=10)

# li=[1,2,2,3,4,4,5]
# ch=[x for x in li if x not in ch]



# def juice(func):
#     def inner(*args):
#         print("with juice")
#         return func(*args)
#     return inner

# @juice
# def ice_cream(flavor):
#     print(f"your favourite {flavor} icecream")

# ice_cream("vanilla")

# count=0
# def greet():
#     global count
#     count+=1
#     print("hello good morning")
#     return count
# print(greet())
# print(greet())


# f=lambda x: x*x
# result=f(5)
# print(result)
nums=[2,1,3,4,6,5,8,9]

evens=list(filter(lambda x: x%2==0,nums))
print(evens)


def palindrome(x):
    return str(x)==str(x)[::-1]

print(palindrome(120))

list1=[1,2,3,4,5]
list2=[7,5,6,8,9]
s=list1+list2
print(s)