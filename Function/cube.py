#    Write a Python program to find cube of any sideber using function.

import math
side =5
def volume(side):
    return side*side*side

def total_surface_area(side):
    tsa= 6*side*side
    return tsa
def lateral_surface_area(side):
    lsa= 4*side*side
    return lsa
def diagonal(side):
    diagonal = math.sqrt(3*side)
    return diagonal


vol = volume(side)
tsa= total_surface_area(side)
lsa = lateral_surface_area(side)
dig= diagonal(side)



print("Volume of Cube is :",vol)
print("Total Surface Area is :", tsa)
print("Lateral surface Area is :",lsa)
print("Diagonal is :" ,dig)