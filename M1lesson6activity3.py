# 1) Ask the user to enter their height in centimeters and store it in `height`.
height=int(input("How tall are you in centimeters?"))
# 2) Ask the user to enter their weight in kilograms and store it in `weight`.
weight=int(input("What's you weight in kilograms?"))
# 3) Calculate BMI using the formula:
BMI=(weight/(height/100)**2)
#    BMI = weight ÷ (height in meters)²
#    (Convert height from cm to meters by dividing by 100.)
#    Store the result in `BMI`.

# 4) Print the BMI value.
print(BMI)
if BMI<18.4:
    print("underweight")
elif BMI<24.9:
    print("healthy")
elif BMI<29.9:
    print("overweight")
elif BMI<34.9:
    print("severely over weight")
elif BMI<39.9:
    print("obese")
else:
    print("severely obese")
#    - Else if BMI is 34.9 or less → print "severely over weight"
#    - Else if BMI is 39.9 or less → print "obese"
#    - Else → print "severely obese"