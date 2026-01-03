# # rev a string
# m="apple"
# rev=""
# for i in m:
#     rev= i +rev

# print(rev)

# #rev a word:

# m="this is an apple"
# rev=" ".join(m.split()[::-1])
# print(rev)

# #check palindrome

# w="malayalam"
# rev=""
# for i in w:
#     rev =i+rev
# if rev==w:
#     print("palindrome")
# else:
#     print("not")

# #count vowels and consonents

# vow="aeiou"
# name="lilly"
# c=0
# v=0


# for i in name:
#     if i not in vow:
#         c +=1
        
#     else:
#         v +=1
# print("consonents",c)
# print("vowels",v)
        
        
        
# #factorial
# def factorial(n):
#     if n==0:
#         return 1
#     else:
#         return n*factorial(n-1)
# print(factorial(7))

# #print nums using recursion

# def nums(n):
#     if n==0:
#         return 
#     nums(n-1)
#     print(n)
# nums(10)

# #fibonacci

# a=0
# b=1
# n=5

# for _ in range(n):
#     print(a)
#     a,b=b,a+b

# #swap without temp

# a,b=2,3
# print(a,b)
# a,b=b,a
# print(a,b)

# #find prime

# # n=5
# # is_prime=True
# # for i in range(2,n):
# #     if n%i==0:
# #         is_prime=False
# #         break
# # if is_prime and n>1:
# #     print("prime")
# # else:
# #     print("not")

# n=10

# for num in range(2,n+1):
#     is_prime=True

#     for i in range(2,num):
#         if num%i==0:
#             is_prime=False
#             break
#     if is_prime:
#         print(num,end="")

# # n = 50

# # for num in range(2, n + 1):
# #     is_prime = True

# #     for i in range(2, num):
# #         if num % i == 0:
# #             is_prime = False
# #             break

# #     if is_prime:
# #         print(num, end=" ")

# ##list
# #remove duplicates

# # s=[1,2,2,3]
# # rev=[]
# # for i in s:
# #     if i not in rev:
# #         rev.append(i)
# # print(rev)

# #remove all duplicated only show uniq

# print("......................")
# s=[1,2,2,3]
# rev=[]
# for i in s:
#     if s.count(i)==1:
#         rev.append(i)
# print(rev)
        

# li=[10,20,5,4,100]

# largest=li[0]
# second=li[0]
# third=li[0]

# for i in li:
#     if i>=largest:
#         third=second
#         second=largest
#         largest=i
#     elif i >=third and i!=second:
#         third=i
#     elif i >=second and i!=largest:
#         second=i
# print(largest)
# print(second)
# print(third)
    
# #merege 2 sortedlist
# a = [1, 3, 5]
# b = [2, 4, 6]
# res=[]

# i=j=0
# while i < len(a) and j < len(b):
#     if a[i]< b[j]:
#         res.append(a[i])
#         i +=1
#     else:
#         res.append(b[j])
#         j +=1

# while i < len(a):
#     res.append(a[i])
#     i +=1

# while j < len(b):
#     res.append(b[j])
#     j +=1

# print(res)

# #rotate list

# list=[1,2,3,4,5]
# k=3

# print(list[-k:] + list[:-k])


# #. First non-repeating character

# stri="SWISS"
# rev=""

# for i in stri:
#     if stri.count(i)==1:
#         rev +=i
#         break
# print(rev)


# #freq count
# w="malayalam"
# freq={}
# # for i in w:
# #     if i in freq:
# #         freq[i]+=1
# #     else:
# #         freq[i]=1

# # print(freq)

# #without counter
# for i in w:
#     freq[i]=freq.get(i,0)+1
# print(freq)

# #palindrome
# w="malayalam"
# rev=""

# for i in w:
#         rev = i+rev

# if rev==w:
#     print("palindrome")
# else:
#     print("not")

# print(rev)

# sorted_dict=dict(sorted(freq.items(),key=lambda x:(x[1],x[0])))
# print(sorted_dict)

# s="hello world"
# print(" ".join(w[::-1] for w in s.split()))

a=["b","c","s"]
b=["a","b","c"]
c=[]
for i in a:
    if i in b:
        c.append(i)
print(c)


s="hello world"
ans=s[0].upper()+s[1::]
print(ans)

s="hello world"
print(" ".join(w[0].upper()+w[1:] for w in s.split()))


a="silent"
b="listean"

if sorted(a)==sorted(b):
    print("anagram")
else:
    print("not")

# arr = [5, 3, 1, 4, 2]
arr=list(a)

n=len(arr)
for i in range(n):
    for j in range(0,n-i-1):
        if arr[j]>=arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print(arr)

arr1=list(b)
n=len(arr1)
for i in range(n):
    for j in range(0,n-i-1):
        if arr1[j]>=arr1[j+1]:
            arr1[j],arr1[j+1]=arr1[j+1],arr1[j]
print(arr1)

if arr==arr1:
    print("anagram")
else:
    print("not")

#find sec largest
lst=[10,5,8,20]
first = second = float('-inf')
for i in lst:
    if i >=first:
        second=first
        first=i

    elif i>=second  and  i != first:
        second=i
print(second)
print(first)

w="sooiss"
ans=""

for i in w:
    if w.count(i)==1:
        ans +=i
        break
print(ans)

#check palindrome without built in
num=123
rev=""
st=str(num)
print(st)
for i in st:
    rev =i +rev

if int(rev)==num:
    print("palindrome")
else:
    print("not")
#print(rev)

w="malayalam"
vow="aeiou"
c=""
v=""
count=0
coun=0
for i in w:
    if i not in vow:
        c+=i
        count +=1
    else:
        v+=i
        coun +=1
print("count of vowels",v,coun)
print("count of consonents",c,count)

s="This is a car"
ans=" ".join(x[::-1]for x in s.split())
print(ans)
ans1="".join(s[::-1])
print(ans1)

#fully reversed
ans2=" ".join(s.split()[::-1])
print(ans2)

#
# 5️⃣ Remove duplicate characters
s = "programming"
res = ""
for i in s:
    if s.count(i)==1:
        res +=i
print(res)

for i in s:
    if i not in res:
        res+=i
print(res)

long="i love longest word"
w=long.split()
print(w)
lo=0
for i in w:
    if len(i)>=lo:
        lo=len(i)
        print(i,lo)

word="hello world"
# w=word.split()
# for i in w: 
#     ans=i[0].upper()+ i[1].upper()
#     print(ans)

word = "hello world"
w = word.split()

ans = " ".join(i[0].upper()+i[1::]for i in w)
print(ans)

s = "hello world"
print(s.replace(" ", "%20"))


# 🔟 String compression (aaabb → a3b2)
s = "aaaaaabbccccd"
res = ""
count=0
for i in s:
    if i not in res:
        count=s.count(i)
        res +=i
        res +=str(count)

print(res)

lst = [10, 50, 20, 8]
largest=lst[0]
second=lst[0]
for i in lst:
    if i >=largest:
        second=largest
        largest=i

    elif i>=second and i !=largest:
        second =i
print(largest)
print(second)

lst = [1, 2, 2, 3]
res = []
for i in lst:
    if lst.count(i)==1:
        res.append(i)
print(res)

#rotate list by k
lst=[1,2,3,4,5]
k=3
ans=lst[-k:]+lst[:-k]
print(ans)

#merge 2 sorted list
a = [1, 3, 5]
b = [2, 4, 6]
merged = []
i = j = 0
while i<len(a) and j<len(b):
    if a[i] <= b[j]:
        merged.append(a[i])
        i+=1
    else:
        merged.append(b[j])
        j +=1
while i < len(a):
    merged.append(a[i])
    i +=1
while j < len(b):
    merged.append(b[j])
    j +=1
print(merged)

nums=[1,3,5]
n=5
for i in range(1,n+1):
    if i not in nums:
        print(i)

nums=[1,2,3,4,5,6,7,8,9]
even=[]
odd=[]
for i in nums:
    if i %2==0:
        even.append(i)
    else:
        odd.append(i)
print(even,odd)

# #reverse list
# rev=[]
# for i in nums:
#     rev =[i] +rev
# print(rev)

# #frequency of elements
# str="malayalam"
# freq={}
# for i in str:
#     freq[i]=freq.get(i,0)+1
# print(freq)

# lst=[1,2,3,4,5]
# lst1=[3,4,8,9]
# common=[]
# for i in lst:
#     if i in lst1:
#         common.append(i)
#         print(common)


# nums=[4,1,7,2,6,3,9]
# n=len(nums)
# for i in range(n):
#     for j in range(0,n-i-1):
#         if nums[j]>nums[j+1]:
#             nums[j],nums[j+1]=nums[j+1],nums[j]
# print(nums)


# #dictionary
# dict={"name":"parvathi","course":"Mca"}
# marks={"maths":100,"eng":90,"evs":50}
# print(sorted(dict.items()))
# print(sorted(dict.items(),reverse=True))
# print(sorted(marks.items(),key=lambda x:x[1],reverse=True))
# for k,v in dict.items():
#     if k=="name" and v=="parvathi":
#         print(k,v)
# print(dict["name"])
# dict["city"]="mavelikara"
# print(dict)

# #update
# dict["name"]="parvathigg"
# print(dict)
# del dict["city"]
# print(dict)

# print(dict.values())
# for k,v in marks.items():
#     if v >=80:
#         print(k,v)
# d3 = {**dict, **marks}
# print(d3)

students = [
    {"name": "Anu", "marks": 85, "course": "Python"},
    {"name": "Ravi", "marks": 72, "course": "Java"},
    {"name": "Meena", "marks": 90, "course": "Python"},
    {"name": "Arjun", "marks": 60, "course": "C"},
    {"name": "Sita", "marks": 78, "course": "Java"}
]

# result = {}
# for s in students:
#     result[s["name"]] = {"marks":s["marks"],"course":s["course"]}
# print(result)
# result = {}
# #show only name and mark
# for s in students:
#     result[s["name"]] = s["marks"]
# print(result)
# #show only name and course
# res={}
# for i in students:
#     res[i["name"]]=i["course"]
# print(res)

# for s in students:
#     print(s["name"])

for s in students:
    if s["course"]=="Python":
        print(s["name"])
total=0
num=len(students)
for s in students:
    total += s["marks"]
    
print(total)
print(num)
avg=total/num
print(avg)

high=0
tot=0

# for s in students:
#     if s["course"] == "Python":
#         tot += s["marks"]
# print(tot)

stud = {
    "Anu": {"marks": 85, "course": "Python"},
    "Ravi": {"marks": 72, "course": "Java"},
    "Meena": {"marks": 90, "course": "Python"},
    "Arjun": {"marks": 60, "course": "C"},
    "Sita": {"marks": 78, "course": "Java"}
}
# for k,v in stud.items():
#     if k=="Meena":
#         print(v["marks"])
# print(stud["Ravi"]["course"])




# for k,v in stud.items():
#     print(v["course"])

for s in stud.values():
    print(s["course"])

for k,v in stud.items():
    if v["marks"]>=80:
        print(k)

stud["Sita"]["marks"]=99
print(stud)

lis=[x*x for x in range(1,10)]
print(lis)

#num >5
num=[11,12,3,4,5]
ans=[x for x in num if x >=5]
print(ans)

ch="malayalam"
ans=[i for i in ch if i not in "aeiou"]
print(ans)

words = ["python", "java", "c"]
ans=[x.upper() for x in words]
print(ans)

# 🟦 MAP() WORKOUT QUESTIONS

# Use map() to square all numbers in a list.
li=[1,2,3,4,5]
ans=list(map(lambda x: x*2,li))
print(ans)


# Convert a list of strings to uppercase using map().
li=["chinnu","minnu","nannu"]
ans=list(map(lambda x: x.title(),li))
print(ans)

# Use map() to find the length of each word in a list.
ans=list(map(lambda x:len(x),li))
print(ans)

# Convert a list of numbers to strings using map().
nums=[1,2,3,4]
ans=list(map(str, nums))
print(ans)



# Add 5 to each element in a list using map().
ans=list(map(lambda x:x+5,nums))
print(ans)

# Use map() with a normal function (not lambda).
def sq(a):
    return a*a
lt=[2,3,4]
ans=list(map(sq,lt))
print(ans)
# Use map() to extract first character of each string.
st=["malayalam","english","hindi"]
ans=list(map(lambda x:x[0],st))
print(ans)
# Convert temperatures from Celsius to Fahrenheit using map().

# Use map() on two lists to add corresponding elements.
a=[1,2,3,4]
b=[4,5,6,7]
ans=list(map(lambda x,y:x+y,a,b))
print(ans)

# Use map() to apply absolute value to a list of integers


# Use filter() to find even numbers in a list.
li=[1,2,3,4,5,6,7,8]
ans=list(filter(lambda x:x%2==0,li))
print(ans)
# Use filter() to find odd numbers in a list.
li=[1,2,3,4,5,6,7,8]
ans=list(filter(lambda x:x%2 !=0,li))
print(ans)

# Filter numbers greater than 10.
li=[1,2,13,4,15,6,7,8]
ans=list(filter(lambda x:x>10,li))
print(ans)
# Filter strings starting with a vowel.
li=["apple","lion","orange","sun"]
ans=list(filter(lambda x:x[0] in "aeiou",li))
print(ans)

# Filter strings with length greater than 5.
ans=list(filter(lambda x:len(x)>=5,li))
print(ans)

# Filter positive numbers from a list.
li=[-1,2,13,-6,7,-8]
ans=list(filter(lambda x:x>0,li))
print(ans)
# Filter negative numbers from a list.
li=[-1,2,13,-6,7,-8]
ans=list(filter(lambda x:x<0,li))
print(ans)

# Filter numbers divisible by both 3 and 5.
li=[1,3,5,30,90,20]
ans=list(filter(lambda x:x%3==0 and x%5==0,li))
print(ans)

# Filter words containing the letter 'a'.
li=["apple","ant","man","mike","petrol"]
ans=list(filter(lambda x:"a" in x,li))
print(ans)
# Filter out empty strings from a list.
li=["apple","ant","man","mike","petrol",""]
ans=list(filter(lambda x: x == "",li))
print(ans)


# Squares of even numbers
nums=[1,2,3,4,5,6]
ans=list(map(lambda x:x*x,filter(lambda x:x%2==0,nums)))
print(ans)


# Use filter() → map() → reduce() to find sum of squares of even numbers.
from functools import reduce
nums=[1,2,3,4,5,6]
ans=reduce(lambda x,y:x+y,map(lambda x:x*x,filter(lambda x:x%2==0,nums)))
print(ans)

# Filter numbers > 5, then multiply each by 2 using map().
li=[1,4,8,2,10,7]

ans=list(map(lambda x:x*2,filter(lambda x: x>5,li)))
print(ans)

# Filter words with length > 3 and convert them to uppercase.
li=["sun","moon","box","apple"]
ans=list(map(lambda x:x.upper(),filter(lambda x:len(x)>3,li)))
print(ans)
# Find average of even numbers using map, filter, reduce.

nums=[1,2,3,4,5,6,7,8]
even=list(filter(lambda x:x%2==0,nums))
avg=reduce(lambda x,y:x+y,even)/len(even)
print(avg)