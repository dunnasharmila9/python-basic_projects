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
