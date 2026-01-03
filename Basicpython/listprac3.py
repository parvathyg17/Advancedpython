# How to check if a number exists in a list (using a loop)?
li=[1,2,3,4,5]
if 3 in li:
    print("exists")
else:
    print("not")

n=5

if n in li:
    print("exists")
else:
    print("not")
        

# number is prime
n=8
pri=[x for x in range(2,11) if len([i for i in range(2,x) if x%i==0])==0]
print(pri)

# if n >1:
#     for i in range(2,n):
#         if n%i==0:
#             print("not prime")
#             break
#     else:
#         print("prime")
# else:
#     print("invalid")
p=[]
for x in range(2,50):
    for i in range(2,x):
        if x%i==0:
            break
    else:
        p.append(x)

print(p)

#Count vowels in a string
# a=[]
# stri="compherension"
# vow="aeiou"
# count=0
# for ch in stri:
#     if ch in vow:
#         vow.replace("*")

#         count+=1
#         a.append(ch)
# print(a)
# cc=set(a)
# print(cc)
# print(count)


# #Find average of numbers in a list
# lis=[1,2,3,4,5,6,7,8]
# c=len(lis)
# su=0
# for i in lis:
#     su+=i
# avg=su/c
# print(avg)




a=[]
stri="compherension"
vow="aeiou"
for v in vow:
    stri=stri.replace(v,"*")
print(stri)

t = ((1,2,3),(4,5,6))
print(t[0][1])   # 5


s = {1, 2, 3}
lst = list(s)
lst.extend([4,4,6])
s = set(lst)
print(t)       # (1, 2, 3, 4)
