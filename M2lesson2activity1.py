# 1) Ask the user to enter a number and store it in `n`.
n=int(input("Enter a number"))
sum=0
for i in range(1,n+1):
    sum=sum+i
print(sum)
# 4) After adding, print the current value of `sum`.
#    (So the user can see how the sum increases step by step.)