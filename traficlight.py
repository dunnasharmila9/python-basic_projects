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
