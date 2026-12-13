#Replacing a with e in a string
a=input("Enter a word: ")

for i in a:
    if i=="a": 
        b=a.replace("a","e")  #since in pyhton string are inmutable
print(b)        