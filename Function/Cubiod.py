import math
length = 5
breath =5
height=5
def Volume(length,breath,height):
    volume= length*breath*height
    return volume


def lateral_surface_area(length,breath,height):
    print('Laterals surface Area is :',2*(length+breath) *height)

def total_surface_area(length,breath,height):
    tsa=2*((length*breath)+(length*height)+(breath*height))
    print("Total surface Area is :",tsa)

def diagonal(length,breath,height):
    diagonal= math.sqrt((length*length)+(breath*breath)+(height*height))
    print("Diagonal is :",diagonal)


diagonal(length,breath,height)
# total_surface_area(length,breath,height)

# lateral_surface_area(length,breath,height)


# vol= Volume(length,breath,height)
# print(vol)