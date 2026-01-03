# Open a file and read its content.

# Use with open() to open "sample.txt" in read mode and print its content.

# Write to a file.

# Create a file "output.txt" and write 3 lines of text into it.

# Append to a file.

# Append a new line "This is an extra line" to "output.txt".

# Read line by line.

# Open "sample.txt" and print each line using a for loop.

# Check file properties.

# Open a file and print its name, mode, and whether it’s closed.

with open("dem.txt","r") as f:
    print(f.read())

with open("samp.txt","w") as f:
    f.write("""First line
second line
third line""")
with open("samp.txt","a") as f:
    f.write("\ni am appending this line")
with open("samp.txt","r")as f,open ("copies.txt","w") as cp:
    for line in f:
        cp.write(line)

with open("copies.txt","r") as f:
    for line in f:
        print(line)
