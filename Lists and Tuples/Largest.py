# finding the lasrgest and second largest element in list without function sort! 
a=[]
n=int(input("Enter the number of index: "))
for i in range(n):
    a.append(int(input("Enter a number: ")))
largest=a[0]   
second=a[1] 
for i in range(n):
    if (a[i]>largest):
        second=largest
        largest=a[i]
print(f"The largest among them is {largest} and the second largest is {second}")            