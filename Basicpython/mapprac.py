#add 5 to every element in a list

lis=[1,2,3,4,5]
res=list(map(lambda x:x + 5,lis))
print(res)

#add coresponding element in a list
a = [1, 2, 3]
b = [4, 5, 6]
ans=list(map(lambda x,y:x+y,a,b))
print(ans)

# Use map() to extract lengths of each string in a list.
words = ["apple", "kiwi", "banana"]
ext=list(map(lambda x:len(x),words))
print(ext)

#int to binary
xo=[1,2,3,4,5]
conv=list(map(lambda x:bin(x)[2::],xo))
print(conv)
print(type(conv))
list1=[1,2,-5,3,-4]
pos=list(map(lambda x: x*x if x>0 else x,filter(lambda x: x>0,list1)))
print(pos)

#oprtns
word = [" apple ", "banana  ", "  cherry"]
ans=list(map(str.upper and str.strip,word))
print(ans)

comp=[x for x in range(1,10)]
print(comp)

nums = [3, 4, 7, 10, 11, 12]
sam=list(filter(lambda x:x%2==0,map(lambda x: x*x ,nums)))
print(sam)

#count words greater than 4 character
words = ["cat", "window", "python", "cup", "elephant"]
ans=list(filter(lambda x:len(x)>4,words))
print(ans)

from functools import reduce
s = [2, 3, 5, 7]
su=reduce(lambda x,y:x+y,map(lambda x: x*x ,s))
print(su)
# Example 3: Find the maximum in a list
ma=reduce(lambda x,y:x if x>y else y,s)
print(ma)

#Square only odd numbers
lis=[1,2,3,4,5,6,7,8]
xc=list(filter(lambda x: x%2 != 0,map(lambda x: x*x,lis)))
print(xc)
# Filter negative numbers and take absolute values
liss=[1,2,3,4,5]

k=reduce(lambda x,y: x+y,filter(lambda x:x%2==0,liss))
print(k)

#. Filter strings that contain 'a' and convert to uppercase
words = ["apple", "sky", "banana", "dog"]
ans=list(map(lambda x:x.upper(),filter(lambda x: "a" in x ,words)))
print(ans)


def is_prime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i ==0:
            return False

    return True
        

        
print(is_prime(2))
s=[1,2,3,4,5,6,7,8,9]
ans=reduce(lambda x,y:x+y,map(lambda x:x*x,filter(lambda x:is_prime(x),s)))
print(ans)

#You have a list of numbers: [1, 2, 3, 4, 5]. Create a new list where each number is squared and then doubled.
n=[1, 2, 3, 4, 5]
ans=list(map(lambda x:2*(x*x),n))
print(ans)
#Given the list [-2, 5, 0, -7, 3, 8], produce a list containing only the non-negative numbers.
m=[-2, 5, 0, -7, 3, 8]
ans=list(filter(lambda x:x>0,m))
print(ans)
#You have ["apple", "banana", "kiwi", "mango"]. Find the total number of characters across all words.
wd=["apple", "banana", "kiwi", "mango"]
ans=list(map(lambda x:len(x),wd))
print(ans)

#Given [1, 2, 3, 4, 5], calculate the product of all the even numbers in the list.
lis=[1,2,3,4,5]
ans=reduce(lambda x,y:x*y,filter(lambda x:x%2==0,lis))
print(ans)
#Capitalize & Filter:
#You have. 
#Create a list of words with the first letter capitalized, but include only words with more than 4 letters.
v= ["apple", "banana", "kiwi", "mango"]
ans=list(map(lambda x: x.title(),filter(lambda x:len(x)>4,v)))
print(ans)

cls = [ {"name": "sudheesh", "mark": 60, "grade": "B"},
        {"name": "hari", "mark": 50, "grade": "C"},
        {"name": "ajo", "mark": 70, "grade": "A"}, 
        {"name": "vinayak", "mark": 40, "grade": "E"} ]
#List all students who scored more than 50 marks.
ans=list(filter(lambda x:x["mark"]>50,cls))
print(ans)
#List all students whose grade is "A".
ans=list(filter(lambda x: x["grade"]=="A",cls))
print(ans)
#List students whose name starts with 'v'.
ans=list(filter(lambda x: x["name"].startswith("a"),cls))
print("name",ans)
#List students who scored less than 60 and more than 40.
ans=list(filter(lambda x:x["mark"]<60 and x["mark"]>40,cls))
print(ans)
#List students who don’t have grade "E".
ans=list(filter(lambda x: x["grade"] != "E",cls))
print(ans)

# Get a list of all student names.

# Get a list of all marks multiplied by 2.

# Create a list of greetings like "Hello Sudheesh".

# Make a list of tuples with (name, mark).

# Make a list of grade letters in lowercase.
ans=list(map(lambda x:x["name"],cls))
print(ans)
ans=list(map(lambda x:x["mark"]*2,cls))
print(ans)
ans=list(map(lambda x:f"hello {x["name"]}",cls))
print(ans)
ans=list(map(lambda x:(x["name"], x["mark"] ), cls))
print(ans)

ans=list(map(lambda x:x["grade"].lower(), cls))
print(ans)

# Find the total marks of all students.

# Find the highest mark.

# Find the lowest mark.

# Concatenate all student names into a single string.

# Calculate the sum of all marks.
ans=reduce(lambda x,y:x+y["mark"],cls,0)
print(ans)
ans=reduce(lambda x,y:x*y["mark"],cls,1)
print(ans)
ans=reduce(lambda x,y:x if x["mark"] > y["mark"] else y,cls)
print(ans)
ans=reduce(lambda x,y:x if x["mark"] < y["mark"] else y,cls)
print(ans)
ans=reduce(lambda x,y:x+y["mark"],cls,0)
print(ans)
ans=reduce(lambda x,y:{"name": x["name"] + y["name"]},cls)["name"]
print(ans)
ans=reduce(lambda acc,y:acc +y["name"],cls," ")
print(ans)



# Get names of students who scored more than 50 in uppercase.

# Get grades of students who scored less than 60.

# Create a list of "name-grade" strings only for students with grade "B" or "A".

# List marks + 10 only for students whose grade is not "E".

# Get names of students starting with vowel letters and capitalize them.

ans=list(map(lambda x:x["name"].upper(),filter(lambda x:x["mark"]>50,cls)))
print(ans)

ans=list(map(lambda x:x["grade"],filter(lambda x:x["mark"]>60,cls)))
print(ans)
ans=list(map(lambda x:f"{x["name"]}-->{x["grade"]}",filter(lambda x:x["grade"]=="A" or x["grade"]=="B",cls)))
print(ans)

ans=list(map(lambda x:x["mark"]+10,filter(lambda x:x["grade"] != "E",cls)))
print(ans)
cls = [ {"name": "sudheesh", "mark": 60, "grade": "B"},
        {"name": "hari", "mark": 50, "grade": "C"},
        {"name": "ajo", "mark": 70, "grade": "A"}, 
        {"name": "vinayak", "mark": 40, "grade": "E"} ]
ans=list(map(lambda x:x["name"].title(),filter(lambda x:x["name"].startswith(("a","e","i","o","u")),cls)))
print(ans)