def convert_currency(amount,currency_type):
    if currency_type=="INR":
        return amount*83.50
    elif currency_type=="EUR":
        return amount*0.92
a=int(input("Enter the amount:"))
c=input("Enter the enter the converted type:")
result=(convert_currency(a,c))
print("converted amount:",result)    