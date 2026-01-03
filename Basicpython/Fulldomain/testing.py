# Write a program to check whether a number is prime.


def prime_check(n):
    if n<=1:
        print("not prime")
        return
    for i in range(2,n):
        if n%i==0:
            print(n," is not prime")
            return
    print(n, "is prime")
        
    
prime_check(10)
# Write a program to find factorial of a number without using built-in functions.

def fact_num(n):
    if n ==0 or n==1:
        return 1
    return n*fact_num(n-1)
print(fact_num(5))


def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

print(factorial(5))



# Write a program to print Fibonacci series up to N terms.

n=10
a=0
b=1
for i in range(n):
    print(a)
    a,b=b,a+b


# Write a program to find the second largest element in a list.

li=[1,2,3,4,5]
first=li[0]
second=li[0]

for i in li:
    if i > first:
        second=first
        first=i
    elif i>second and i !=first:
        second =i
print("higest is",first)
print("second highest is",second)

# Write a program to rotate a list by k positions.
li=[1,2,3,4,5]
k=3
print(li[-k:] + li[:-k])

# Write a program to merge two sorted lists without using sort().

a=[1,3,5]
b=[2,4,6,7]
i=0
j=0
res=[]
while i < len(a) and j < len(b):
    if a[i]<b[j]:
        res.append(a[i])
        i+=1
    else:
        res.append(b[j])
        j+=1
while i < len(a):
    res.append(a[i])
    i+=1
while j < len(b):
    res.append(b[j])
    j+=1
print(res)

print(sorted(a + b))


# Write a program to find the first non-repeating character in a string.
s="siwiwssq"
res=""
for i in s:
    if s.count(i)==1:
        res +=i
        break
print(res)


# Write a program to check whether two strings are anagrams.
s="silent"
l="listen"
if sorted(s)==sorted(l):
    print("anagram")
else:
    print("not")

# Write a program to count frequency of each character in a string.
w="malayalam"
freq={}
for i in w:
    freq[i]=freq.get(i,0)+1
print(freq)

# Write a program to remove duplicate elements from a tuple.
num=(1,2,3,4,2,4)
s=()
for i in num:
    if i not in s:
        s +=(i,)
print(s)


# Write a program to sort a tuple without converting it to a list.
num=(8,2,5,1,7)
num=list(num)
n=len(num)
for i in range(n):
    for j in range(0,n-i-1):
        if num[j] > num[j+1]:
            num[j],num[j+1]=num[j+1],num[j]
print(tuple(num))

# Write a program to find the index of an element in a tuple.
num=[1,2,3,4,6]
x=4
for i, val in enumerate(num):
    if val == 6:
        print(i)
        break
# Write a program to find common elements between two lists using set.
lis1=[1,2,3,4]
lis2=[2,8,3,9]
print(set(lis1) & set(lis2))

ans=set(lis1).intersection(set(lis2))
print(ans)

# Write a program to check whether one set is a subset of another.
se1={9,8}
set2={1,2,3,4,5}
print(se1.issubset(set2))

# Write a program to find symmetric difference of two sets.
se1={1,2,8,3}
set2={1,2,3,4,5}
print(set2 ^ se1)
data = {
    'a': 10,
    'b': 20,
    'c': 10,
    'd': 30,
    'e': 20
}
# Write a program to sort a dictionary by value.
ans=sorted(data.items(),key=lambda x:x[0])
print(ans)

# Write a program to find duplicate values in a dictionary.
seen={}
dup={}
for k,v in data.items():
    if v in seen:
        dup[v]=dup.get(v,1)+1
    else:
        seen[v]=1
print(dup)
 
    

# Write a program to group elements with same keys from a list of tuples.


# Create a dictionary with name, age, and course and print it.
student={"name":"parvathy","age":24,"course":"python"}
print(student)

# Access the value of a key from a dictionary.
print(student.values())
print(student["name"])

# Add a new key–value pair to an existing dictionary.
student["mark"]=100
print(student)

# Update the value of an existing key in a dictionary.
student["mark"]=10
print(student)

# Delete a key from a dictionary.
del student["age"]
print(student)
# Print all keys of a dictionary.
print(student.keys())

# Print all values of a dictionary.
print(student.values())

# Check whether a key exists in a dictionary.
for k in student.keys():
    if "name" in k:
        print(k)

# Count the number of keys in a dictionary.
print(len(student))


# Create a dictionary from two lists (keys list and values list).
li1=[1,2,3,4,5]
li2=[100,200,300,400,500]
dicts=dict(zip(li1,li2))
print(dicts)


# Write a program to count frequency of each character in a string using a dictionary.
w="malayalam"
freq={}
for i in w:
    freq[i]=freq.get(i,0)+1
print(freq)

# Write a program to count frequency of words in a sentence.
sen="this is a car and this is a apple"
sen1=sen.split()
freq={}
for i in sen1:
    freq[i]=freq.get(i,0)+1
print(freq)

# Find the first non-repeating character in a string using a dictionary.


# Find the most frequent element in a list using a dictionary.
num=[1,2,3,4,2,1,3,7,2,1,2]
freq={}
for i in num:
    freq[i]=freq.get(i,0)+1
print(freq)
max_ele=max(freq,key=freq.get)
print(max_ele)

max_count = {k:v for k,v in freq.items() if k==max_ele}

print(max_count)


# Find the least frequent element in a list.



# Create a list of squares of even numbers from 1 to 30.
num=[x*x for x in range(1,31)]
print(num)

# From a list of strings, create a list of words that start with a vowel.
li=["apple","orange","sun","lion"]
ans=[x for x in li if x[0] in "aeiou"]
print(ans)

# Flatten a nested list and include only odd numbers.
nums = [1, [2, 3], [4, 5, 6], 7, [8, 9]]

ans = [x for i in nums for x in (i if isinstance(i, list) else [i]) if x % 2 != 0]
print(ans)


# Replace numbers from 1 to 20 such that:
li=[1,20,3,4,5,15,11,45,67,90]
ans=["null" if x in range(1,21) else x for x in li]
print(ans)


lst = [[1,2,3],[4,5],[6,7,8]]
ans=[x for sub in lst for x in sub]
print(ans)

# store "Fizz" if divisible by 3

# store "Buzz" if divisible by 5

# otherwise store the number

# From a sentence, create a list of unique words using comprehension.

# Given a list of numbers, create a list where:

# store number if it is prime

# else store 0

# Create a list of lengths of words that have length > 3.

# Generate a list of (number, square) pairs for numbers 1 to 10.

# From a list of strings, extract digits only using comprehension.

# Convert a list of Celsius temperatures to Fahrenheit.
