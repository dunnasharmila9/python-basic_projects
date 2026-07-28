# Question 3: Dynamic Password Generator
# Write a function generate_password(length)
# that takes a target length, uses the built-in random module
# to generate a password using letters and numbers,
# and returns the generated password.
#
# Example 1:
# Input: generate_password(6)
# Output: "a7K9p2"
#
# Example 2:
# Input: generate_password(8)
# Output: "xR4v1WqL"
import random
import string
def generate_password(length):
    characters=string.ascii_letters+string.digits
    password=""
    for i in range(length):
        password+=random.choice(characters)
    return password
len=int(input("Enter the length of  password:"))
result=generate_password(len)
print("generated password=",result)
    