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


