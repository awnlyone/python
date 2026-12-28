#!/usr/bin/env python3
import sys
indoor = None

low = 13.0
high = 15.0

if len(sys.argv) == 3:
    low=float(sys.argv[1])
    high=float(sys.argv[2])

for line in sys.stdin:
    if line.strip() == "":
        continue
    outside_temp = float(line)

    if indoor is None:
        indoor = outside_temp

    if indoor < low:
        action = "heating"
        indoor += 0.5
    elif indoor > high:
        action = "cooling"
        indoor -= 0.5
    else:
        action = "nothing"
        if indoor < outside_temp:
            indoor += 0.25
        elif indoor > outside_temp:
            indoor -= 0.25    

    print(outside_temp, "-", action, "-", indoor, flush=True)