# Write a program to create a new file and write 5 lines into it.
# 2️⃣ Write a program to append a new line to an existing file without overwriting it.
# 3️⃣ Read a file and print all lines one by one using a for-loop.
# 4️⃣ Write a program that counts how many lines are in a file.
# 5️⃣ Write a program that counts how many words are in a file.
# 6️⃣ Write a program that copies the content of one file into another file.
# 7️⃣ Write a program to read a file and print only the lines that contain the word “Python”.
# 8️⃣ Write a program to store a list of names into a file (one name per line).
# 9️⃣ Write a program that reads the first 10 characters of a file.
# 🔟 Write a program that removes all blank lines from a file and writes the cleaned content into a new file.

with open("dem.txt","w") as f:
    f.write("""haiiii i am parvathy
i love to dance
currently i studied in brototype
thankyou""")
with open("dem.txt","r")as f:
    print(f.read())

count=0
with open("dem.txt","r") as f:
    for line in f:
        count+=1
    print(count)
with open("dem.txt","r") as f:
    for line in f:
        print(line)
with open("dem.txt","a") as f:
    f.write("\ni am appending this line")

with open("dem.txt","r") as f:
    for line in f:
        if "love" in line:
            print("exists")

names = ["Alice", "Bob", "Charlie", "David"]

with open("dem.txt", "a") as f:
    for name in names:
        f.write(name + "\n")

with open("dem.txt","r") as f, open("dem10.txt","w") as fi:
    for line in f:
        fi.write(line)

li=["sreya","malu","chinnu"]
with open("nums.txt","w") as f:
    for i in li:
        f.write(i +"\n")







    