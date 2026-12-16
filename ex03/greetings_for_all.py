#!/usr/bin/env python3

def greetings(text = "noble starnger"):

    if isinstance(text, int):
       print("Error! it was not a name ")
    else:
     print(f"Hello,{text}")

greetings('Alexandra')
greetings('Wil')
greetings()
greetings(42)
