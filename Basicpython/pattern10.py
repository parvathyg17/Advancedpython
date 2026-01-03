# *****
# ****
# ***
# **
# *

# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# s="malayalam"
# re=s[::-1]
# print(re)
# if s==re:
#     print("palindrome")
# else:
#     print("not")
# li=[1,2,3,4,5]
# print(li)
# li.insert(2,0)
# print(li)

# du=[1,1,2,3,4,4]
# c=[]
# for i in du:
#     if i in c:
#         du.remove(i)
# print(du)

dic={"name":"parvathy"}
dic["age"]=23
print(dic)
set1={1,2,3}
set2={3,4,5}
set3=set1 & set2
print(set3)


students = [
    {
        "id": 1,
        "name": "Alice",
        "age": 20,
        "math": 95
    },
    {
        "id": 2,
        "name": "Bob",
        "age": 21,
        "math": 85
    },
    {
        "id": 3,
        "name": "Charlie",
        "age": 19,
        "math": 88
    }
]
for i in students:
    if i["math"]>80:
        print(i["name"])
