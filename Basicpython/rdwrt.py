# import os

# filename = "demo.txt"

# # Create or overwrite file
# with open(filename, "w") as f:
#     f.write("This is a demo file.\nLearning file handling in Python.")

# # Read file
# with open(filename, "r") as f:
#     print("File contents:\n", f.read())

# # Append new text
# with open(filename, "a") as f:
#     f.write("\nAppended text successfully.")

# # Check existence and size
# if os.path.exists(filename):
#     print(f"\n'{filename}' exists.")
#     print("File size:", os.stat(filename).st_size, "bytes")

# # Rename the file
# os.rename(filename, "renamed_demo.txt")
# print("\nFile renamed successfully.")


import pickle
student=["parvathi","riya","sree"]


with open ("student.pk1","wb") as f:
    pickle.dump(student,f)



# with open("student.pk1","rb") as f:
#     load=pickle.load(f)
# print(load)
import os
value = os.environ.get("MY_VAR", "default_value")



print(value)

