# 1) Ask the user to enter a word or sentence and store it in `text`.
text=input("Enter a sentence")
# 2) Reverse the string stored in `text` and store the reversed result in `revText`.
print(text[::-1])
# (Reversing means the last character becomes first, and the first becomes last.)
rev_text=text[::-1]
# 3) Replace `text` with the reversed string (set `text` equal to `revText`).
n=len(text)
# 4) Print a message saying you are showing the reversed string.
print(text[0])
# 5) Print the reversed string stored in `text`.
print(text[-1])
print(text[0:5])