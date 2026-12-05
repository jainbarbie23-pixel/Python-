# 1) Take the total withdrawal amount as input from the user and store it in `Amount`.
Amount=int(input("What's the total withdrawl amount?"))
# 2) Find how many 100-rupee notes are needed:
#    Divide `Amount` by 100 (whole number division) and store it in `note_1`.
note_1=Amount//100
# 3) Find the remaining amount after taking out 100-rupee notes:
#    Use the remainder of `Amount` after dividing by 100.
note_2= Amount%100 
# 4) From the remaining amount, find how many 50-rupee notes are needed:
#    Divide the remainder by 50 (whole number division) and store it in `note_2`.
note_2//=50
# 5) Find the remaining amount after taking out 50-rupee notes:
#    Use the remainder after dividing by 50.
note_3=(Amount%100)%50
# 6) From the remaining amount, find how many 10-rupee notes are needed:
#    Divide the remainder by 10 (whole number division) and store it in `note_3`.
note_3//=10
# 7) Print the number of 100-rupee notes, 50-rupee notes, and 10-rupee notesp
print(note_1)
print(note_2)
print(note_3)