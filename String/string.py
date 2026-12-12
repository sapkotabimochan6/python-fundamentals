# Counting the number of vowels and consonant
a=input("Enter a string (word): ")
Vc=0
Cc=0
for i in a:
    if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
        Vc+=1
    else:
        Cc+=1
print(f"There are {Vc} number of vowels and {Cc} number of consonants in the word! ")            
