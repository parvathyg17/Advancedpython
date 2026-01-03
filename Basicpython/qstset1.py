# student = {
#     "name": "Arun",
#     "age": 20,
#     "math": 100,
#     "science": 90,
#     "english": 78,
#     "history": 88,
#     "city": "Chennai"
# }
# #👉 Print only the keys and values of subject
# print(student.keys())
# print(student.values())
# print(student.items())

# #Print only the keys and values of subjects (ignore name, age, city).
# for k,v in student.items():
#     if k not in("name","age","city"):

#      print(k,":",v)

# #Calculate the total and average marks of all subjects.
# total=0
# count=0
# for k,v in student.items():
#    if k in ( "math","science","english","history"):
#     total+=v
#     count+=1
# avg=total/count
     
# print(total)
# print(avg)

# #Calculate the total and average marks of all subjects.

# sub={k:v for k,v in student.items() if k in ("math","science","english","history")}
# total=sum(sub.values())
# print(total)
# countt=len(sub)
# print(countt)
# avg=total/countt
# print(avg)
# hig=max(sub.values())
# low=min(sub.values())
# print("highest mark",hig,)
# print("lowest mark:",low)

# for k,v in sub.items():
#   if v==hig:
#     print("highest mark in",k,v)

# # mm=min(sub,key=sub.get)
# # print(mm)
  
      
# #👉 Add a new key "computer" with marks 95 to the dictionary.
# #Then update "english" marks to 85.
# student["computer"]=95
# print(student)
# student["english"]=85
# print(student)

# #display all keys in sorted order
# student1 = {
#     "name": "Arun",
#     "age": 20,
#     "math": 100,
#     "science": 90,
#     "english": 78,
#     "history": 88,
#     "city": "Chennai"
# }
# sort=sorted(student.keys())
# print(sort)

# #Write a program that prints only the subject names where the marks are greater than 80.
# for k,v in student1.items():
#   if k in ("math","science","english","history") and v > 80:
#     print(k)


# student2 = {
#     "name": "Arun",
#     "age": 20,
#     "math": 95,
#     "science": 88,
#     "english": 75,
#     "history": 90,
#     "computer": 82
# }
# #Remove all non-numeric (string) items from the dictionary and print the new dictionary.
# new={}
# for k,v in student2.items():
#   if isinstance(v,int):
#     new[k]=v
# print(new)

# new2={k:v for k,v in student2.items() if isinstance(v,int)}
# print(new2)

# #. Find the subject(s) where the mark is equal to the average mark

# coun=len(new2)
# totall=sum(new2.values())
# avgg=totall/coun

# print(int(avgg))

# for k,v in new2.items():
#   if v==avgg:
#     print(k,v)

# #Create a new dictionary where keys are subjects and values are either “Pass” or “Fail”.
# nw={k: "pass" if v > 70 else "fail" for k,v in new2.items()}
# print(nw)

# #Reverse the key–value pairs of the subject marks dictionary.
# rv={v:k for k,v in new2.items()}
# print(rv)
# extra = {"project": 85, "sports": 92}

# #. Merge this student dictionary with another dictionary:
# comb=student2.items() | extra.items() #set wise update or combine
# print(comb)
# student2.update(extra) #built in update
# print(student2)
# un={**student2,**extra} #unpacking
# print("un",un)

# #print the highest
# print(new2)
# first = second = 0
# for v in new2.values():
#     if v > first:
#         second = first
#         first = v
#     elif v > second and v != first:
#         second = v

# print("Highest value is:", first)
# print("Second highest value is:", second)




# values=list(new2.values())
# sm=values[0]
# for v in new2.values():
#   if v < sm:
#     sm=v

# print("smallest element is:",sm)
# for k,v in new2.items():
#   if sm==v:
#     print("smallest sub key",k)
# hig=values[0]
# for v in new2.values():
#   if v> hig:
#     hig=v
# print("highest value is",hig)

# stu={  "math": 95,
#     "science": 88,
#     "english": 75,
#     "history": 90,
#     "computer": 82}
 
# r={v:k for k,v in stu.items()}
# print(r)

# print(min(stu, key=stu.get))
# print(min(stu.values()))


# d = {"a":10, "b":20}
# d.update({"b":50})
# print(d["b"])




# d={"name":"parvathy","Age":23,"city":"mavelikara"}
# print(d)
# d["name"]="archana"
# print(d)
# s={"education":"mca","hobbie":"singing"}
# merged={**d,**s}
# print(merged)
# del d["city"]
# print(d)
# d.update({"maths":100,"hindi":25})
# print(d)

students = {
    "Asha": 88,
    "Ravi": 72,
    "Meena": 95,
    "John": 59,
    "Kiran": 43
}
