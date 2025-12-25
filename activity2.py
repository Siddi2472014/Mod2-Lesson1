units=float(input("Enter number of units consumed: "))
if units<=50:
    bill_amount=units*2.6+25
elif units>50 and units<=100:
    bill_amount=units*3.25+35
elif units>100 and units<=200:
    bill_amount=units*5.26+45
else:
    bill_amount=units*8.45+75
print("The total electricity bill is:",bill_amount)