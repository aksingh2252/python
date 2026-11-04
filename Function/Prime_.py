# Write a Python program to check a number is prime, perfect number or not.

num = 8
def isprime(num):
    i=2
    while i < num :
        if num %2==0:
            return False
            break
        i+=1
    else:
        return True
    

print(isprime(num))