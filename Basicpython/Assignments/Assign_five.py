# write a program to show the grade obtained by a student after he/she enters their total mark percentage.
# Program should accept an input from the user and display their grade as follows

mark =float(input("enter your mark:"))
if(mark >=0 and mark <=100):
    if mark >= 90 and mark <=100:
        print("A")

    elif mark >=80 and mark < 90:
        print("B")

    elif mark >=70 and mark < 80:
        print("C")

    elif mark >=60 and mark < 70:
        print("D")

    elif mark >=50 and mark < 60:
        print("E")

    else:
        print("Failed")
else:
    print("invalid")
