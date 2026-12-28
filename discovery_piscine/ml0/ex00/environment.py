#!/usr/bin/env python3
import time
import sys

if len(sys.argv) != 2:
    print("Error: choose a season: spring, summer, autumn or winter")
    sys.exit()

season = sys.argv[1].lower()
if season == "spring":
    low= 7.5
    high= 19.5
elif season == "summer":
    low= 22.0
    high= 34.0
elif season == "autumn":
    low= 10.0
    high= 22.0
elif season == "winter":
    low= 0.0
    high= 12.0      
else:
    print("Error: choose a season: spring, summer, autumn or winter")
    sys.exit()      

temperature = low
temp=0.5

while True:
    print(temperature, flush=True)
    temperature += temp
    if temperature >= high:
        temp = -0.5
    if temperature <= low:
        temp = 0.5    
    time.sleep(1)    