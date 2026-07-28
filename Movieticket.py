# Question 3: Movie Ticket Pricing Engine
# Write a function calculate_ticket(age, showtime_hour).
#
# Rules:
# - Normal price = 12
# - Children (age < 12): 50% discount
# - Seniors (age > 65): 30% discount
# - Matinee show (before 4 PM): Additional ₹2 discount
#
# Example 1:
# Input: calculate_ticket(10, 14)
# Output: 4.0
#
# Example 2:
# Input: calculate_ticket(70, 18)
# Output: 8.4
def movie_ticket(age,showtime_hour):
    if age<12:
        r=(50/100)*12
        if showtime_hour<16:
            r=r-2
        return r    
    elif age>65:
        r=(30/100)*12
        if showtime_hour<16:
            r=r-2
        return r
age=int(input("Enter your Name:"))
showtime_hour=int(input("Enter the showtime_hour:"))
result=movie_ticket(age,showtime_hour)
print(result)        

                
