# Question 2: Traffic Light Fine Calculator
# Create a function check_traffic_fine(color, speed).
#
# Rules:
# - If the light is Red and speed > 0, return "Fine issued".
# - If the light is Yellow and speed > 20, return "Warning issued".
# - Otherwise, return "No fine".
#
# Example 1:
# Input: check_traffic_fine("Red", 10)
# Output: Fine issued
#
# Example 2:
# Input: check_traffic_fine("Green", 50)
# Output: No fine
def traficlight(light,speed):
    if light=="Red" and speed>0:
        return "Fine issued"
    elif light=="yellow" and speed>20:
        return "Warning issued"
    else:
        return "NO Fine"
color=input("Enter the color of light:")
speed=int(input("Enter the speed of vehicle:"))
result=traficlight(color,speed)
print(result)    
