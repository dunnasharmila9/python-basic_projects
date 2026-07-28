# Question 4: Random Dice Roller Game
# Write a function roll_dice(sides) that uses the random module
# to simulate rolling a die with the specified number of sides.
#
# Example 1:
# Input: roll_dice(6)
# Output: 4
#
# Example 2:
# Input: roll_dice(20)
# Output: 17
import random
def roll_dice(sides):
    return random.randint(1,sides)
sides=int(input("Enter the no.of sides on the dice:"))
result=roll_dice(sides)
print("rolled result:",result)

