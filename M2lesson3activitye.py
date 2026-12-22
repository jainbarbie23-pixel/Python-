# 1) Ask the user to enter a number and store it in `num`.
num=int(input("Enter a number"))
# 2) Set `sum` to 0.
#    (This will store the total of the cubes of each digit.)
sum=0
# 3) Copy `num` into `temp`.
temp=num
#    (We will change `temp` while checking digits, but we must keep `num` unchanged.)
while temp>0:
    digit=temp%10
    sum=sum+(digit**3)
    temp=temp//10
    
# 4) Repeat while `temp` is greater than 0:
#    a) Find the last digit of `temp` and store it in `digit`.
#    b) Add (digit × digit × digit) to `sum`.
#    c) Remove the last digit from `temp` so you can move to the next digit.
if sum==num:
    print("Armstrong number")
else:
    print("not an armstrong number")
# 5) After the loop, compare `num` and `sum`:
#    - If they are the same, print: `num` is an Armstrong number.
#    - Otherwise, print: `num` is not an Armstrong number.