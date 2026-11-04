radius =5
def volume(radius):
    radius = 4*(radius*radius*radius*3.14)/3 
    return radius
    

def lateral_surface_area(radius):
    lsa= 4*3.14*radius*radius
    return lsa
    

def total_surface_area(radius):
    tsa= 4*3.14*radius*radius
    return tsa
    

vol = volume(radius)
lsa=  lateral_surface_area(radius)
tsa = total_surface_area(radius)


print("Volume is :",vol)
print("Lateral Surface Area is :",lsa)
print("Total surface Area is :",tsa)