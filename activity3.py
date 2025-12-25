print("Choose your pick \n1. bike \n2. car")
choice=int(input("Enter your choice (1 or 2): "))
if choice==1:
    print("You have chosen bike")
    print("Choose your pick \n1. bike \n2. scooter")
    s=input(("Enter your choice (1 or 2): "))
    if s=="1":
        print("You have chosen bike, please wait for your ride.")
    else:
        print("You have chosen scooter, please wait for your ride.")
if choice==2:
    print("You have chosen car")
    print("Choose your pick \n1. SUV \n2. Sedan")
    s=input(("Enter your choice (1 or 2): "))
    if s=="1":
        print("You have chosen SUV, please wait for your ride.")
    else:
        print("You have chosen Sedan, please wait for your ride.")