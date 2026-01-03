# a = [1, 2, 3, 4]
# b = [3, 4, 5, 6]
# # com=[x for x in a if x in b]
# com =[]

# for i in a:
#     if i in b:
        
#         com.append(i)
# print(com)

# #Separate even and odd numbers.
# a1=[1,2,3,4,5,6,7,8]
# eve=[]
# od=[]
# for i in a1:
#     if i%2==0:
#         eve.append(i)
#     else:
#         od.append(i)
# print(eve)
# print(od)

# #reverse a list
# a1=[1,2,3,4,5,6,7,8]
# n=len(a1)
# ab=[]

# # for i in range(n//2):
# #     a1[i],a1[n-i-1]=a1[n-i-1],a[i]
# # print(a1)


# for i in range(n-1,-1,-1):
#     ab.append(a1[i])
# print(ab)



# Find duplicates in a list.
nums = [1, 2, 3, 2, 4, 1]
dup = []
for i in nums:
    if i not in dup:
      
        dup.append(i)
print(dup)

#Count frequency of each element.
check=[]
for i in nums:
    if i not in check:
        count =0
        for j in nums:
            if i==j:
                count+=1
        print(i,count)
        check.append(i)


#         nums = [1, 2, 2, 3, 3, 3]
# freq = {}
# for x in nums:
#     freq[x] = freq.get(x, 0) + 1
# print(freq) //built in

#Find intersection & union of two lists.
a = [1, 2, 3]
b = [3, 4, 5]

ac=set(a)
bc=set(b)
inter=ac & bc
inter=list(inter)
uni=ac | bc
uni=list(uni)
print(ac,bc)
print(inter,uni)