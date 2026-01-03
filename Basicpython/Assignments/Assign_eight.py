n = int(input("enter a num")) 

# #right triangle
# for i in range(1, n+1):
#     for k in range(n-i):
#         print(" " ,end=" ")
#     for j in range(1, i+1):
#         print("*", end=" ")
#     print()

 #left triangle
for i in range(n):
    for j in range(i+1):
        print("*", end=" ")
    print()

#inverted triangle
# for i in range(n,0,-1):
#     for j in range (i,0,-1):
#         print("*" , end=" ")
#     print()
 


