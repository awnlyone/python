#!/usr/bin/env python3
import sys
import re

if len(sys.argv) != 3:
    print("none")
else:
    found = re.findall(sys.argv[1], sys.argv[2])
    if len(found) == 0:
        print("none")
    else:
        print(len(found))
