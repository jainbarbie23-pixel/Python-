# 1) Ask the user to enter the number of electricity units consumed and store it in `units`.
units=int(input("Enter number of electricity units consumed?"))
if units<50:
        amount=units*2.60
        surcharge=25
elif units<=100:
        amount=(50*2.60)+(units-50)*3.50
        surcharge=35
elif units<=200:
        amount=(50*2.60)+(50*3.50)+(units-100)*5.26
        surcharge=45
else:
        amount=(50*2.60)+(50*3.60)+(100*5.26)+(units-200)*8.45
        surcharge=75
total=amount+surcharge

print(f"total%.2f",total)
# 4) Print the electricity bill (`total`) in 2 decimal places.