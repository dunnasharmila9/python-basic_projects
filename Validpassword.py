# Question 6: Password Strength Validator
# Write a function validate_password(pwd).
#
# Conditions:
# - Password length must be at least 8 characters.
# - Must contain at least one digit.
# - Must contain at least one special character (!, @, #).
#
# Return:
# - "Strong"
# - "Moderate"
# - "Weak"
#
# Example 1:
# Input: validate_password("Password123!")
# Output: Strong
#
# Example 2:
# Input: validate_password("pass1")
# Output: Weak
def validpassword(password):
    has_digit=False
    has_special=False
    for ch in password:
        if ch.isdigit():
            has_digit=True
        if ch in "@#!":
            has_special=True
    c=0        
    if has_digit:
        c+=1
    if has_special:
        c+=1
    if len(password)>=8:
        c+=1 
    if c==3:
        return "It is astrong password"
    elif c==2:
        return "It is amoderate password"
    else:
        return "It is weak password"
password=input("Enter the password:")
result=validpassword(password)
print(result)


           
