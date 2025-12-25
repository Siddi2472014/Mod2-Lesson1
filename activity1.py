a=float(input("Enter your attendance percentage: "))
b=input("Do you have a medical cause (Enter y/n): ")
if b=="y":
        print("You are allowed to sit in the exam.")
else:
    if a>=75:
        print("You are allowed to sit in the exam.")
    else:
        print("You are not allowed to sit in the exam.")