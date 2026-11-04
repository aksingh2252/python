#  Write a Python program to find diameter, circumference and area of circle using functions.
r=2
def Diameter(r):
    return 2*r

def Circumference(r):
    return 2*3.14*r

def Area(r):
    return 3.14*r*r


Diameter = Diameter(r)
Circumference = Circumference(r)
Area = Area(r)

print("Diameter = " , Diameter)
print("Circumference = ", Circumference )
print("Area = ", Area)
