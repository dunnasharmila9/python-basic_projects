# Question 5: E-Commerce Shipping Cost Estimator
# Write a function calculate_shipping(total, destination).
#
# Rules:
# - Domestic: Free shipping if total > 50, otherwise 5.
# - International: Shipping cost is 15,
#   but only 5 if total > 150.
#
# Example 1:
# Input: calculate_shipping(60, "Domestic")
# Output: 0
#
# Example 2:
# Input: calculate_shipping(200, "International")
# Output: 5
def calculate_shipping(total,destination):
    if destination=="Domestic":
        if total>=50:
            return 0
        else:
            return 5
    else:
        if total>=150:
            return 5
        else:
            return 15
total_cost=int(input("Enter the cost of item:"))
Destination=input("Enter the the destination:")
result=calculate_shipping(total_cost,Destination)
print("Shipping cost=",result)        
