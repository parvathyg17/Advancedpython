with open("zap1.txt","w") as f:
    f.write("hii i am parvathi")
    f.write("hii i am again parvathi")

with open("zap1.txt","r") as f:
    for i in f:
        print(i)

lines = ["Apple\n", "Orange\n", "Mango\n"]

with open("fruits.txt", "w") as f:
    f.writelines(lines)

with open("fruits.txt","r") as f:
    for i in f:
        print(i)

with open("zap1.txt","a") as f:
    f.write("\n iam appending this line")