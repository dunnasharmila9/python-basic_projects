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
    