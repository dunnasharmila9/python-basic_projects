import random
def roll_dice(sides):
    return random.randint(1,sides)
sides=int(input("Enter the no.of sides on the dice:"))
result=roll_dice(sides)
print("rolled result:",result)

