# Reversing my string without using [::-1].
a=input("Enter a string: ")
rev_string="" 
# making a variable for the reverse string 
for i in range (len(a)-1, -1, -1):
    #    works like loop in c (initail position,conditon,increament/decreament)
    rev_string+=a[i]
print(rev_string)    