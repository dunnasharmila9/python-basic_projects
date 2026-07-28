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


           
