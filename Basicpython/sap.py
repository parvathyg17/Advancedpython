# file=open("demo10.txt","w")
# file.write("hello i am learning python")
# file.close()

# file = open("demo10.txt", "r")
# print(file.read())
# file.close()


# file = open("demo10.txt", "a")
# file.write("\nThis line is added later.")
# file.close()


with open("ajay.txt","w")as f:
    f.write("python learning")
with open("ajay.txt","a") as f:
    f.write("\nappending this line")

with open("ajay.txt","r") as f:
    print(f.read())