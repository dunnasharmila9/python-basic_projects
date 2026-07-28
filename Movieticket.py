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

                
