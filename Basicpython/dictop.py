# #1. Create a dictionary of 3 students with their marks and print all keys.
# stud=dict([(1,"parvathi"),(2,"adhi"),(3,"kukku")])
# stud1={1:"mittu",2:"minnu",3:"deep"}
# print(stud,stud1)

# #add key and value
# stud1[4]="millu"
# print(stud1)

# #update
# stud1[1]="mahesh"
# print(stud1)
# stud1[0]=stud1.pop(1)
# print(stud1)


# # print((s1 * 3).split())

# s1 = "Hello"
# s1 = s1.replace("H", "M")
# print(s1)
# words="python is awesome"
# res=words.split()
# print(res)
# res1=' '.join(res)
# print(res1)
# print(s1.find("l"))

# # nm="paraa23aathi"
# # if nm.isalpha():
# #     print("all are alpha")
# # else:
# #     print("not")
# # l=(1,2,3)
# # s=l.reverse()
# # print(s)
# # print(tuple(l))



# print(dir(list))
# print(help(list))

# stud2={1:"mittu",2:"minnu",3:"deep"}
 
# # for k,v in stud2.items():

li=[1,6,2,7,3]
n=len(li)
for i in range(n-1):
    for j in range(i+1,n):
        if li[i]>li[j]:
            li[j],li[i]=li[i],li[j]
print(li)


