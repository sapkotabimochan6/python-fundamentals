# Reversing a string without using [::-1]
a = input("Enter a string: ")
rev_string = ""  # Create a variable to store the reversed string

# Similar to a C-style loop (initial position, stop boundary, increment/decrement)
# Python's range() stops before -1, so the last index visited is 0
for i in range(len(a) - 1, -1, -1):
    rev_string += a[i]

print(rev_string)