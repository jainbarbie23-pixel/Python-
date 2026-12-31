num = int(input("Pick any integer"))      
n = num           
binary = ""       

while n > 0:
    remainder = n % 2
    binary = str(remainder) + binary
    n = n // 2

print("Number" + str(num) + " =  in binary= " + binary)
