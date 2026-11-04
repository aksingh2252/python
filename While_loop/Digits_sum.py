#Write a Python program to calculate sum of digits of a number. 

digit = 1234
sum =0
while digit > 0:
    num = digit % 10
    sum += num
    num = num // 10

print("Total digit Sum is = ",sum)