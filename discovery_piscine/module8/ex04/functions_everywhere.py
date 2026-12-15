#!/usr/bin/env python3

import sys

def shrink(x):
    print(x[:8])

def enlarge(x):
    while len(x) < 8:
        x += 'Z'
    print(x)

if len(sys.argv) == 1:
    print("none")
else:
    for p in sys.argv[1:]:
        if len(p) < 8:
            enlarge(p)
        elif len(p) > 8:
            shrink(p)
        else:
            print(p)