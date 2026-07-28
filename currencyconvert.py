# Question 2: Currency Converter with Modules
# Create a function convert_currency(amount, currency_type)
# that converts US Dollars to either EUR (multiply by 0.92)
# or INR (multiply by 83.50) based on user input.
# Return the converted amount.
#
# Example 1:
# Input: convert_currency(100, "INR")
# Output: 8350.0
#
# Example 2:
# Input: convert_currency(50, "EUR")
# Output: 46.0
def convert_currency(amount,currency_type):
    if currency_type=="INR":
        return amount*83.50
    elif currency_type=="EUR":
        return amount*0.92
a=int(input("Enter the amount:"))
c=input("Enter the enter the converted type:")
result=(convert_currency(a,c))
print("converted amount:",result)    