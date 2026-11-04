#Write a Python program to calculate product of digits of a number. 

num = 1234
product=1
while num>0:
    digit=num % 10
    product= product*digit
    num = num //10
    
print ("Total Product is = ",product)
