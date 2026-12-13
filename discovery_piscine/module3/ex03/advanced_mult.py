#!/usr/bin/env python3

n1 = 0
while n1 <= 10:
    t = "Table of " + str(n1) + ":"
    n2 = 0
    while n2 <= 10:
        t = t + " " + str(n1 * n2)
        n2 += 1
    print(t)
    n1 += 1