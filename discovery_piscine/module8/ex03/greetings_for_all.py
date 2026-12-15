#!/usr/bin/env python3

def greetings(n="noble stranger"):
    if isinstance(n, str):
        print(f"Hello, {n}.")
    else:
        print("Error! It was not a name.")

greetings('Alexandra')
greetings('Wil')
greetings()
greetings(42)