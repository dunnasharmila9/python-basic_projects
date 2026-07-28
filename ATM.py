# Question 1: ATM Cash Withdrawal Simulator
# Write a function atm_withdraw(balance, amount)
# that checks whether the withdrawal amount is a multiple of 10,
# whether sufficient balance is available,
# and returns the updated balance after withdrawal.
#
# Example 1:
# Input: atm_withdraw(500, 200)
# Output: 200 dispensed, New Balance: 300
#
# Example 2:
# Input: atm_withdraw(500, 55)
# Output: Invalid amount
def ATM_withdraw(balance,amount):
    if amount%10==0 and amount<balance:
        balance=balance-amount
        return f"{amount} Dispense,NewBalance:{balance}"
    elif amount>balance:
        return "In  Sufficient Balance"
    else:
        return "Invalid Amount"
balance=int(input("Enter the balance:"))
amount=int(input("Enter the amount to withdraw:"))
result=ATM_withdraw(balance,amount)
print(result)            


