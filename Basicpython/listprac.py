#Create a list of 5 integers and print it.
from numpy import sort


nums=[10,20,30,40,50]
print(nums)

nu=list(nums)
print(nu)

#Access and print the 3rd element.
print(nums[2])

#Change the 2nd element to 99.

nums[1]=99
print(nums)

nums = [10, 20, 30, 40]
nums.insert(1, 99)
nums.extend([50,60,70])
nums[4:4]=[31,32,33]
a=nums[5]
print(nums)
print(a)


number=[1,2,3,4,5,6]
if 3 in number:
    print("exists")
else:
    print("not")


fruits = ["apple", "banana", "cherry"]
if "banana" in fruits:
    print("exists")
else:
    print("not")
print(len(fruits))
print(len(nums))

#find max_num

numb=[1,2,3,4,5,6,7]
maxn=numb[0]
for num in numb:
    if num > maxn:
        maxn=num
print(maxn)

    
# print("max:",max(numb))

nums = [5, 10, 15, 20]
min_num = nums[0]

for n in nums:
    if n < min_num:
        min_num = n

print("Minimum:", min_num)


#sort
s=[2,10,4,3,7,12]
# nu=len(s)
# for i in range(nu):
#     for j in range(i+1,nu):
#         if s[i] > s[j]:
#             s[i],s[j]=s[j],s[i]
# print(s)
# li=sort(s)
# print(li)

#reverse a list
num=[5,10,15,20,25]
# le=len(num)
# for i in range(le//2):

#     num[i],num[le-i-1]=num[le-i-1],num[i]
# print(num)
# print(num[0])


#without reverse index
# for i in range(len(num)-1,-1,-1):
#     print(num[i],end=" ")


# print(num[3])

#create a new list with sq of num 
n=[1,2,3,4,5]
nu=[x**2 for x in n ]
print(nu)

sq=[]
for i in n:
    sq.append(i**2)
print(sq)

#combine two list in to one 
n=[1,2,3,4,5]
m=[6,7,8,9,10]
c=n+m
print(c)

#Count occurrences of an element.
n=[1,1,2,4,2,2,6]
s=n.count(2)
print(s)


#4 Display elements greater than 10.


n=[1,2,3,10,11,15,20,80]
a=[]
for i in n:
    if i > 10:

        a.append(i)
print(a)

# even numbers from a list
# even_no=[x for x in n if x%2==0]


n1=[1,2,3,3,11,15,20,20]
a1=[]
# for i in n1:
#     a1.append(i)
# print(a1)

for i in n1:
    if i not in a1:
        a1.append(i)
print(a1)

s=list(set(n1))
print(s)

# lst=input("enter your list:").split()
# print(lst)

#flatten a list
matrix = [[1, 2], [3, 4], [5, 6]]
flat=[]

for row in matrix:
    for i in row:
        flat.append(i)
print(flat)

#commom among two

a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
com=[x for x in a for x in b]

# for i in a:
#     for i in b:
#         if i in a and b:
#         com.append(i)
print(com)



# st="madam"
# rev=st[::-1]
# n=len(st)
# for i in range(n//2):
#     st[i],st[n-i-1]=st[n-i-1],st[i]
# print(st)


# if st==rev:
#     print("palindrome")
# else:
#     print("not")
   
# for ch in st:


i=1
n=11
while (i > n):
    print(i)
    i+=1
    

