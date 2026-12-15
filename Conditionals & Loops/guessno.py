# A number guessing game
import random
n=random.randint(1,100)
count=0
while True:
    a=int(input("Enter a number: "))
    count+=1
    if a==n:
        print("You have guess correct word!")
        print(f"and you have guessed the number in {count} tries!")       
        break 
    elif a>n:
        print("Your number is higher than the number! ")
        
    elif a<n:     
        print("Your number is lower than the number! ")
          