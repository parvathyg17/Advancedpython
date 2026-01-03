sq_num=[i**2 for i in range(1,6)]
print(sq_num)

even_list=[i for i in range(1,11) if i %2 ==0]
print(even_list)

odd_list=[i for i in range(1,11) if i % 2 !=0]
print(odd_list)


names=["alice","bob","carol"]
name_list=[name.upper() for name in names]
print(name_list)

word=[name[0] for name in names]
print(word)
print(names[1][0])