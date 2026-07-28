# Question 6: Custom Countdown Timer Module
# Import the built-in time module and write a function
# countdown(seconds) that counts down from the given number,
# pausing for one second between each count using time.sleep(1),
# and finally prints "Time's up!".
#
# Example 1:
# Input: countdown(3)
# Output:
# 3
# 2
# 1
# Time's up!
#
# Example 2:
# Input: countdown(2)
# Output:
# 2
# 1
# Time's up!
import time
def countdown(seconds):
    for i in range(seconds,0,-1):
        print(i)
        time.sleep(1)
    print("Time up")
C=int(input("Enter the countdown time:"))
countdown(C)         