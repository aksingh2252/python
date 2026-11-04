#Write a Python program to check whether a number is prime or not.
num = 5


def isprime(num):
    i = 2
    while i < num:
        if num % i == 0:
         return "NOt Prime"
         break
        i += 1
    else:
        return "Prime"
 

print(isprime(num))




