# Reverse a list without using reverse() or slicing ([::-1]).

li=[1,2,3,4,5]
a=[]

n=len(li)
# for i in range(n//2):
#     li[i],li[n-i-1]=li[n-i-1],li[i]
# print(li)

for i in range(n-1,-1,-1):
    a.append(li[i])
print(a)
#Given a list of numbers, square each element using a loop or list comprehension.
lii=[1,2,3,4,5,6,7,8]
ss=[x**2 for x in lii ]
print(ss)
m=lii[0:8]
print(m)