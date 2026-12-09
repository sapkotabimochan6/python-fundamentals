# Checking whether a number is prime.
a=int(input("Enter a number: "))
isP=1
if a<2:
    print("Enter a valid number! ")
for i in range (2,int(a/2)):
    if a%i==0:
        isP=0
        break
if isP==1:
    print(f"{a} is a prime number")
else:    
    print(f"{a} is not a prime number")