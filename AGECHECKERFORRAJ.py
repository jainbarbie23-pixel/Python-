age = int(input("How old are you! "))
interest = input("What do you want to learn in this class? Options a coding, b math, c science, d english: ")

a = "coding"
b = "math"
c = "science"
d = "english"

# 1. Age check (nested)
if age >= 10:
    if age <= 20:
        print("You are eligible to join this class!")
    else:
        print("Sorry, you aren't eligible for this class")
else:
    print("You aren't eligible for this class")

# 2. Course check (separated)
if 10 <= age <= 20:
    print(interest)
    if a == interest:
        print("THIS COURSE IS JUST FOR YOU ! We cannot wait for you to join")
    elif b == interest:
        print("This class isnt for you please try another class!")
    elif c == interest:
        print("This class isnt for you please try another class of your interest!")
    elif d == interest:
        print("This class isnt for you please try another class of your interest!")
    else:
     print("Sorry this course isnt the right fit for you thank you for considering this class")
else:
    print("Thank you for your time")

    
    


