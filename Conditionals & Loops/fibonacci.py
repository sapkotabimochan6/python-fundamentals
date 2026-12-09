# Printing the first n Fibonacci numbers.
n=int(input("Enter the terms in the fibonacci series: "))
a=0
b=1
print(f"{a} {b} ",end="")
for i in range (1,n+1):
    c=a+b
    print(f"{c} ",end="")
    a=b
    b=c