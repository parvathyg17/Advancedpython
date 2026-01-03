# Write a program to check whether a student has passed or 
# failed in a subject after he or she enters their mark (pass mark for a subject is 50 out of 100).
# Program should accept an input from the user and output a message as “Passed” or “Failed”
# mark = int(input("enter your mark:"))
# if mark >= 50:print("passed")
# else: print("failed:")

# mark = int(input("enter your mark:"))
# if mark in range(1,100):
#     if mark >=50:
#         print("passed")
#     else:print("failed")
# else:print("invalid")

mark = float(input("enter your mark:"))
if mark >=0 and mark <=100:
    if mark >=50:
        print("passed")
    else:print("failed")
else:print("invalid")