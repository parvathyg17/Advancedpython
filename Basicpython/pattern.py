# for i in range(1,6):
#     for j in range(1,i+1):
#         print("*", end =" ")
#     print()

n=5
for i in range(1,6):
    for k in range(n-i):
        print(end ="  ")
    for j in range(1,2*i):
        print("*", end =" ")
    print()

# li=[print('*' * i) for i in range(1, 6)]
# print(li)

# for i in range(5,0,-1):
#     for j in range(i,0,-1):
#         print("*", end =" ")
#     print()

# li=[print(' * ' * i) for i in range(5, 0,-1)]
# print(li)
# n=5

# for i in range(1,n+1):
#     for k in range(n-i):
#         print(end=" ")
#     for j in range(1,i+1):
#         print(j, end =" ")
#     print()

# for i in range((n+1)-1,0,-1):
#     for k in range(n-i):
#         print(end=" ")
#     for j in range(i,0,-1):
#         print(j, end =" ")
#     print()



n = 5

for i in range(1, n + 1):
    # Spaces
    for s in range(n - i):
        print(" ", end="  ")

    # Increasing numbers
    num = i
    for j in range(i):
        print(num, end="  ")
        num += 1
    num -=2
    for j in range(i-1):
        print(num, end="  ")
        num-=1
    
    print()
