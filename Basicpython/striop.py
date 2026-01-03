# Reverse a string

# Convert a string to uppercase

# Count the vowels in a string

# Replace "a" with "x" in a string

# Remove space at the start and end of a string (strip())

# Swap first and last characters of a string

# Check whether a given string is palindrome

# Remove all white space characters in a string

# Count the occurrence of each character in a string

# Check two strings are anagram or not

# Find the longest word in a sentence

# Reverse the string (alternate method)

a="apaple"
b="orange"

print(a[::-1])
rev=reversed(a)

print(a.upper())

print(a.lower())

print(a.swapcase())

print(a.title())
s=a.replace("a","x")
print(s)

c="shittu"
c=c[:0] +"f"+ c[1:]
print(c)



# Count the vowels in a string
st="computer"
vow="aeiou"
count=0
for ch in st:
    if ch in vow:
        count+=1
print(count)

bt="compliment"
ct=[ch for ch in bt if ch in vow]
print(len(ct))


# Remove space at the start and end of a string (strip())

strs="     lekshmi     "

print(strs.strip())


# Swap first and last characters of a string


s = "english"

if len(s) >1:

    s =s[-1]+s[1:-1]+s[0]
print(s)
    
tt="littu"
t=tt[1:-1]
print(t)

# Check whether a given string is palindrome

pal="malayalam"
rev=pal[::-1]
print(rev)
if pal == rev:
    print("palindrome")
else:
    print("not")


# Count the occurrence of each character in a string

count={}


for ch in pal:
    if ch in count:
        count[ch]+=1
    else:
        count[ch]=1
print(count)


# Check two strings are anagram or not
st1="listen"
st2="silent"
if sorted(st1)==sorted(st2):
    print("anagram")
else:
    print("not")
        

# Reverse the string (alternate method)
rev =""
st="nandhu"
for ch in st:
    rev=ch+rev
print(rev)

# Find the longest word in a sentence
long=""
sen="hii i am parvathy"
li=sen.split()
for w in li:
    if len(w) > len(long):
        long=w
print(long,len(long))