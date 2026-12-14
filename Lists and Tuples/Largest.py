# finding the lasrgest element in list without function sort! 
a=[]
n=int(input("Enter the number of index: "))
for i in range(n):
    a.append(int(input("Enter a number: ")))
largest=a[0]    
for i in range(n):
    if (a[i]>largest):
        largest=a[i]
print(f"The largest among them is {largest}")            