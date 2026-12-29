number = int(input("Enter a 3 digit number - "))
n1=1
number1=number
while number > 0:
    n1=number%10
    n2=(number//10)%10
    n3=(number//100)-(number%100*0)
    print(n1,n2,n3,sep="")
    break



