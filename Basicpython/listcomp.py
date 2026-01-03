squares=[x**2 for x in range(1,11)]
print(squares)

even_no=[x for x in range(1,21) if x%2==0]
print(even_no)

#Create a list of all vowels from the string "comprehension".
txt="comprehension"
vow=[ch for ch in txt if ch in "aeiou"]
print(vow)

divs=[x for x in range(1,11) if x%3==0]
print(divs)

#3x3 matrics
mat1 = [[j for j in range(5)] for i in range(3)]
print(mat1)

mat = [(x,y) for x in range(3) for y in range(3)]
print(mat)

#remove duplic
nums = [1, 2, 2, 3, 4, 4, 5]
dup=[x for x in set(nums)]
print(dup)

dic={x:x**3 for x in range(1,6)}
print(dic)

nums = [10, -4, 6, -9, 3]
neg = [0 if x < 0 else x for x in nums]
print(neg)

floats = [1.2, 3.0, 9.5, 4, 7.4]
con=[int(x) for x in floats]
print(con)

nums = [1, 2, 3, 4, 5]
tag=["even" if x%2==0 else "odd" for x in nums]
print(tag)

matrix = [[-1, 2, -3], [4, -5, 6], [-7, 8, 9]]
cv=[x for row in matrix for x in row if x > 0]
print (cv)