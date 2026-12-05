# 1) Ask the user to enter marks for 4 subjects: math, english, science, and hindi.
#    Store each mark in its own variable.
math1=int(input("Enter your marks for the subject math"))
hindi1=int(input("Enter your marks for the subject hindi"))
science1=int(input("Enter your marks for the subject science"))
english1=int(input("Enter your marks for the subject english"))

# 2) Add all 4 subject marks and store the total in `sum`.
sum= math1+english1+hindi1+science1
# 3) Print the total marks stored in `sum`.
total_percentage=sum/400*100
# 4) Calculate the percentage:
#    - Divide `sum` by 400 (total maximum marks for 4 subjects, assuming each is out of 100)
#    - Multiply the result by 100
#    Store the final value in `perc`.
print(total_percentage)
# 5) Print the percentage stored in `perc`.