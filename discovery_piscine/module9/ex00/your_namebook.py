#!/usr/bin/env python3

def array_of_names(names):
    r = []
    for y, name in names.items():
        r.append(f"{y.capitalize()} {name.capitalize()}")
    return r

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}
print(array_of_names(persons))