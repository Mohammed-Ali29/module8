#!/usr/bin/env python3

import sys

def shrink(text):
  print(text[:8])


def enlarge(name):
 return name + "Z"*(8- len(name))



if len(sys.argv) == 1 :
 print("none")

else: 
  for name in sys.argv[1:]:
    if  len(name) < 8:
     print(enlarge(name))
    elif len(name) > 8:
     print(shrink(name))
    else:
     print(name)
