# 1) Display a menu asking the user to select a ride:
ride=input("Bike or Car")
if ride=="Bike":
   choice=input("Scooty or Scooter")
   if choice=="scooty":
       print("you have selected scooty")
   else:
       print("you have selected scooter")
       
elif ride=="Car":
    choice3=input("Sedan or Suv")
    if choice3=="Sedan":
        print("you have selected a sedan")
    else:
        print("you have selected a Suv")

else:
    print("Wrong choice!!")

# 5) Else (if `choice` is not 1 or 2):
#    Print "Wrong choice!"