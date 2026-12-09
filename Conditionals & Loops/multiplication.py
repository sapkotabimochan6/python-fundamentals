#Printing the multiplication table of a number.
a=int(input("Enter a number you want multiplication table of: "))
for i in range (1,11):
    print(f"{a}x{i}={a*i}")