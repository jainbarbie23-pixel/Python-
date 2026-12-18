 # 1) Ask the user to enter a word or sentence and store it in `string`.
string=input("Enter a word or sentence")
string2=""
for ch in string:
 string2=ch+string2
    
print(string)
print(string2)
    



# 3) Loop through each character `i` in `string`:
#    - Add the character `i` in front of `string2`
#    - This builds the reversed string step by step.

# 4) Print the original string (`string`).

# 5) Print the reversed string (`string2`).