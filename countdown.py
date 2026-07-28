import time
def countdown(seconds):
    for i in range(seconds,0,-1):
        print(i)
        time.sleep(1)
    print("Time up")
C=int(input("Enter the countdown time:"))
countdown(C)         